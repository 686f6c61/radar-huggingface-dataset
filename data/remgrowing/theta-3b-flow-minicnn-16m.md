# RemGrowing/theta-3B-flow-minicnn-16m

## Resumen

Theta-3B Post-Trained Weight Generator (`flow_model_16m_v8_mini_cnn`) es un modelo generador de pesos entrenado por RemGrowing sobre el espacio latente del autoencoder de pesos Theta-3B de WeightSpaceLabs. No es un modelo de lenguaje: dado un prompt de texto que especifica tres categorías de CIFAR-10, sintetiza directamente el `state_dict` de una red convolucional pequeña (`TargetMiniResCNN`, ~65K parámetros) que actúa como clasificador de imágenes de 3 clases a 32x32 píxeles, sin ningún paso de gradiente en tiempo de inferencia.

El generador es un transformer encoder de 6 capas con unos 16,7M de parámetros que implementa flow matching en el espacio latente de pesos (Positional Latent Flow Matching), con embeddings posicionales a nivel de token (0..2047), embeddings de coordenadas estructurales 3D y condicionamiento de capa LAPE. Requiere el autoencoder Theta-3B preentrenado para decodificar los latentes generados a tensores PyTorch, lo que supone una dependencia externa que no se incluye en el repositorio (0,1 GB).

Es relevante como prueba de concepto de generación de pesos por prompt: sustituye el entrenamiento por descenso de gradiente por una única pasada de generación. Sobre el subconjunto de 3 clases de CIFAR-10 alcanza un 67,4% de accuracy con decodificación directa y un 83,6% tras recalibrar las estadísticas de BatchNorm, frente al 80,4% del modelo profesor entrenado con SGD/AdamW. El alcance es muy acotado: 24 combinaciones de clases, imágenes de 32x32 y condicionamiento por hash de palabras, no por un encoder de lenguaje abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PositionalLatentFlowModel`: transformer encoder de 6 capas con flow matching en espacio latente de pesos, embeddings posicionales de token (0..2047), embeddings de coordenadas estructurales 3D y condicionamiento de capa LAPE |
| Parametros totales | ~16,7M (generador); modelo objetivo `TargetMiniResCNN` ~65K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts de plantilla fija con 3 nombres de clase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; condicionamiento limitado a los 10 nombres de clase de CIFAR-10 en ingles |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch: `flow_model_16m_v8_mini_cnn.pt`) |

## Arquitectura y entrenamiento

El generador es un transformer encoder de 6 capas que opera en el espacio latente del autoencoder de pesos Theta-3B. La entrada combina el prompt de texto (codificado mediante embeddings de hash de palabras centrados, específicos para los 10 nombres de clase de CIFAR-10) con embeddings posicionales de token que cubren el rango 0..2047, embeddings de coordenadas estructurales 3D que describen la posición de cada tensor dentro del `state_dict` objetivo, y condicionamiento de capa LAPE. Sobre esa representación se aplica flow matching posicional latente para generar los latentes que Theta-3B decodifica a tensores PyTorch.

El entrenamiento se organiza en un pipeline de 4 fases (`theta_posttrain_v8.py`) sobre el dataset CIFAR-10, con 24 combinaciones de clases. El modelo objetivo es `TargetMiniResCNN`, un clasificador RGB de 3 clases a 32x32 con capas `BatchNorm2d`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO (no aplicables en este contexto). La innovación principal es la generación de pesos sin gradiente en inferencia, con una recalibración posterior de BatchNorm mediante una pasada forward-only de 20 batches.

## Capacidades

- Generación de pesos de un clasificador de imágenes de 3 clases (`TargetMiniResCNN`) a partir de un prompt de texto con el formato `3-class image classifier for <clase1> <clase2> <clase3>`.
- Condicionamiento sobre las 10 categorías de CIFAR-10: airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck.
- Síntesis de `state_dict` completo en una sola pasada, sin entrenamiento por gradiente en inferencia.
- Recalibración de estadísticas de BatchNorm (`recalibrate_bn`) con un lote pequeño de imágenes sin etiquetar para mejorar la accuracy tras la decodificación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: el condicionamiento usa hash de palabras en inglés sobre un vocabulario cerrado de 10 clases.
- No dispone de modo thinking, visión ni audio; el modelo genera pesos, no procesa imágenes directamente.

## Casos de uso

- Investigación en generación de pesos: permite estudiar cómo un flow matching en espacio latente puede producir `state_dict` funcionales sin optimización, usando CIFAR-10 como banco de pruebas controlado.
- Prototipado rápido de clasificadores: generar en segundos un clasificador de 3 clases para un subconjunto concreto de CIFAR-10 y evaluar su viabilidad antes de invertir en entrenamiento completo.
- Docencia y divulgación: ilustrar de forma tangible la diferencia entre entrenar con gradiente y generar pesos condicionados por prompt, con métricas reproducibles (67,4% frente a 80,4% del profesor).
- Benchmarking de autoencoders de pesos: usar el generador como carga de trabajo para medir la calidad de reconstrucción y decodificación del autoencoder Theta-3B.
- Experimentos de inicialización: emplear los pesos generados como inicialización de un `TargetMiniResCNN` y comparar la convergencia frente a inicialización aleatoria.
- Estudio de recalibración de normalización: analizar el impacto de recalibrar BatchNorm con 20 batches forward-only sobre pesos generados, un patrón transferible a otros pipelines de síntesis de pesos.
- Pruebas de infraestructura de inferencia: validar despliegues que requieran menos de 8 GB de VRAM (pico ~3,33 GB durante la decodificación con Theta-3B).

## Benchmarks y rendimiento

Evaluación sobre el subconjunto de 3 clases de CIFAR-10 con el prompt `"3-class image classifier for airplane automobile deer"`:

| Etapa | Accuracy de test | Notas |
|---|---|---|
| Azar (3 clases) | 33,3% | Línea base |
| Modelo profesor (SGD/AdamW) | 80,4% | Referencia objetivo |
| Pesos generados (decodificación directa) | 67,4% | Cero pasos de gradiente |
| Pesos generados (tras recalibración de BN) | 83,6% | 20 batches forward-only de estadísticas BN |

## Requisitos de hardware

- VRAM: funciona con holgura en 8 GB; pico de ~3,33 GB durante la decodificación con Theta-3B.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, el límite documentado es de 8 GB de VRAM.
- Despliegue: scripts PyTorch propios (`inference.py`); requiere instalar el repositorio `theta` (`pip install -e /path/to/theta_repo`) y colocar los pesos de Theta-3B en `./theta3B/theta-3B`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de generación de pesos por prompt en la documentación proporcionada. La única referencia interna es el modelo profesor entrenado con SGD/AdamW (80,4% de accuracy) y el propio autoencoder Theta-3B del que depende.

| Modelo | Parámetros | Contexto | Accuracy (3 clases CIFAR-10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (generador) | ~16,7M | no disponible | 67,4% / 83,6% tras BN | MIT | Hugging Face |
| Profesor `TargetMiniResCNN` (SGD/AdamW) | ~65K | no aplica | 80,4% | no disponible | Referencia interna |
| Alternativas de generación de pesos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prueba de concepto experimental: solo se entrenó sobre 24 combinaciones de clases de CIFAR-10 con imágenes de 32x32; no generaliza a otros datasets ni resoluciones.
- El condicionamiento textual usa embeddings de hash de palabras centrados sobre los 10 nombres de clase, no un encoder de lenguaje abierto; los prompts fuera de la plantilla o con sinónimos no funcionarán.
- Dependencia externa obligatoria: los pesos de Theta-3B no se incluyen en el repositorio y deben obtenerse del release oficial.
- La decodificación directa rinde por debajo del profesor (67,4% frente a 80,4%); la recalibración de BatchNorm con datos del dominio objetivo es necesaria para alcanzar 83,6%.
- Riesgo de alucinación en sentido amplio: los pesos generados pueden producir clasificadores con comportamiento impredecible fuera de las combinaciones vistas.
- Sin datos publicados sobre sesgos, idiomas distintos del inglés ni rendimiento en producción.
- Licencia MIT para el código y los pesos del generador; el uso comercial está permitido, pero conviene verificar la licencia del modelo base Theta-3B y del dataset CIFAR-10.
- No apto para tareas de NLP, visión directa, agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RemGrowing/theta-3B-flow-minicnn-16m
- Modelo base Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
- Repositorio `theta` (dependencia de instalación): no disponible en la información proporcionada
