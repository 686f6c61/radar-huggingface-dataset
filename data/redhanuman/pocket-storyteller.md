# Redhanuman/pocket-storyteller

## Resumen

Pocket Storyteller es un modelo de lenguaje de generacion de texto extremadamente pequeno (5,57 millones de parametros) desarrollado por Redhanuman, entrenado desde cero sobre el dataset TinyStoriesV2 para escribir cuentos infantiles en ingles. Su propuesta central es la eficiencia radical: el modelo cuantizado ocupa 4,6 MB y se ejecuta integramente dentro de una pestana de navegador en JavaScript plano, sin servidor, sin GPU y sin librerias externas.

El modelo resuelve un problema concreto de divulgacion e investigacion: demostrar que un transformer funcional puede entrenarse en 9 horas sobre una CPU de 4 nucleos y desplegarse en cualquier dispositivo con un navegador. No compite en capacidades generales con modelos de gran escala; su valor es pedagogico y de prototipado de inferencia on-device.

Arquitectonicamente es un transformer decoder-only de 6 capas, dimension 256 y 8 cabezas de atencion, con una ventana de contexto de 256 word-pieces y un vocabulario propio de 4.096 tokens. La relevancia actual reside en su caracter reproducible: el autor documenta el proceso de entrenamiento, la cuantizacion y las metricas de evaluacion con detalle inusual para un modelo de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (6 capas, 256 de dimension, 8 cabezas de atencion) |
| Parametros totales | 5.573.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 word-pieces |
| Tipos de cuantizacion | 8 bits para la tabla de word-pieces y 6 bits para el resto; el autor documenta alternativas de 4 a 32 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors; exportacion a JavaScript embebido en HTML |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con atencion multi-cabeza estandar, sin innovaciones arquitectonicas como atencion lineal o mezcla de expertos. La unica particularidad de diseno es su escala minima: 6 capas, 256 dimensiones ocultas y 8 cabezas, con un tokenizador propio de 4.096 word-pieces entrenado especificamente para este modelo. La ventana de contexto es de 256 word-pieces.

El entrenamiento se realizo desde cero sobre la totalidad de TinyStoriesV2 (2,7 millones de historias, 557 millones de word-pieces) en 57.954 pasos, durante 9 horas sobre una CPU de 4 nucleos sin GPU. El autor documento tres rondas de entrenamiento con calentamiento y decaimiento de learning rate; la version final es la media de los ultimos 16 checkpoints de la segunda ronda, separados 250 pasos, tecnica que mejoro la loss de 1,396 a 1,384 sobre una muestra de 1,02 millones de word-pieces. Se uso Intel AMX para acelerar las multiplicaciones en 16 bits (`train.py --fast`), con verificacion de que la direccion de aprendizaje coincide con el calculo en 32 bits hasta 0,9999. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto narrativo en ingles: escribe cuentos infantiles coherentes a nivel de frase y parrafo corto.
- Coherencia de personajes: cuando una historia tiene dos o mas personajes con nombre, elige el nombre correcto el 92,5% de las veces.
- Prediccion del siguiente token: acierta el primer candidato el 66,0% de las veces.
- Visualizacion de distribucion: la demo muestra los 8 word-pieces mas probables en cada posicion y permite reescribir la historia eligiendo una alternativa.
- Control de creatividad: parametro de "imagination" que ajusta la temperatura de muestreo.
- Ejecucion on-device en navegador mediante JavaScript plano, sin dependencias.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Demostracion educativa de funcionamiento de un LLM: el modelo permite inspeccionar la distribucion de probabilidad en cada token y entender visualmente como un transformer predice texto, sin infraestructura.
- Prototipado de interfaces de escritura asistida: la demo muestra como construir un editor que sugiere continuaciones y permite al usuario elegir entre alternativas, reutilizable como base para herramientas de autoria.
- Aplicaciones offline en navegador: al caber en un unico archivo HTML de 4,6 MB, puede distribuirse como recurso educativo sin conexion en escuelas o entornos sin red.
- Generacion de cuentos para ninos en aplicaciones web ligeras: integrable en sitios estaticos sin backend ni coste de inferencia en servidor.
- Investigacion sobre cuantizacion extrema: el autor documenta el impacto de cada nivel de bits sobre la loss, lo que sirve como referencia para estudiar el compromiso tamano-calidad en modelos minimos.
- Ensayo de tecnicas de entrenamiento en CPU: el codigo y las metricas publicadas permiten reproducir el pipeline completo en hardware de consumo y experimentar con variantes.
- Generacion de texto con control de creatividad: el parametro de "imagination" permite ajustar el grado de sorpresa de las continuaciones, util en aplicaciones de escritura creativa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Loss en datos no vistos (antes de packing) | 1,384 |
| Loss en datos no vistos (despues de packing) | 1,387 |
| Muestra de evaluacion | 1,02 millones de word-pieces |
| Primer candidato correcto | 66,0% |
| Personaje correcto (con dos o mas nombres) | 92,5% |
| Velocidad en Node | 100-160 word-pieces/s |
| Velocidad en navegador (headless Chromium, maxima) | 60-105 word-pieces/s |

El autor advierte que la loss se calcula por word-piece del tokenizador propio del modelo y no es comparable directamente con modelos que segmentan el texto de forma distinta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y navegador.
- Cabe en cualquier dispositivo con navegador moderno: el archivo del modelo pesa 4,6 MB y el HTML completo se ejecuta en una pestana.
- Despliegue: archivo HTML autonomo, copia de los tres archivos de `web/` en cualquier hosting estatico, o ejecucion en Node para inferencia por linea de comandos.
- Latencia y throughput: 100-160 word-pieces/s en Node y 60-105 word-pieces/s en navegador headless sobre una CPU de 4 nucleos.
- Entrenamiento: reproducible en una CPU de 4 nucleos en 9 horas; no requiere GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Pocket Storyteller | 5,57 M | 256 | MIT | Cuentos infantiles, on-device en navegador |
| TinyStories (modelos de referencia de Eldan y Li) | 1-33 M | variable | MIT (segun implementacion) | Cuentos infantiles, referencia academica |
| GPT-2 small | 124 M | 1.024 | MIT | Generacion de texto general en ingles |

La comparacion con TinyStories es la mas directa, ya que Pocket Storyteller se entrena sobre ese dataset. Frente a GPT-2 small, el modelo de Redhanuman es aproximadamente 22 veces menor en parametros y esta especializado en un dominio estrecho. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera cuentos infantiles en ingles; no es util para codigo, matematicas, razonamiento general ni conversacion.
- Contexto de 256 word-pieces: insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de alucinacion y perdida de coherencia en historias largas, dado el tamano del modelo y la ventana de contexto.
- Sesgos: al entrenarse exclusivamente en TinyStories, hereda los sesgos y simplificaciones de ese corpus sintetico.
- La loss no es comparable con la de otros modelos por diferencias de tokenizacion.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantias de calidad para produccion real.
- El autor advierte que rondas adicionales de entrenamiento aportarian mejoras decrecientes (0,05 en la segunda ronda frente a 0,13 en la primera).
- La fecha de creacion del repositorio (diciembre de 2026) y las metricas registradas en esas fechas deben tomarse como datos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Redhanuman/pocket-storyteller
- Demo Space: https://huggingface.co/spaces/Redhanuman/pocket-storyteller
- Archivo HTML autonomo: https://huggingface.co/Redhanuman/pocket-storyteller/resolve/main/pocket-storyteller.html
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
