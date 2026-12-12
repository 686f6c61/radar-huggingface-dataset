# oteam/proteinmpnn-noise010

## Resumen

ProteinMPNN (variante noise010) es una implementación no oficial del modelo de diseño de secuencias de proteínas ProteinMPNN, publicado originalmente por Dauparas et al. en Science (2022). El modelo resuelve el problema de *inverse folding*: dada una estructura tridimensional de esqueleto proteico fija, genera secuencias de aminoácidos que son compatibles con esa geometría. Esta variante concreta, mantenida por el equipo OFoldX, incorpora ruido de coordenadas de 0,10 Å durante el entrenamiento para mejorar la robustez frente a estructuras imperfectas.

La relevancia de esta variante radica en su tolerancia al ruido: los modelos de inverse folding entrenados con backbone perfecto suelen degradarse cuando se aplican a estructuras experimentales (crio-EM, cristalografía de baja resolución) o a modelos predichos por AlphaFold. El ruido de 0,10 Å actúa como regularización y permite un mejor rendimiento en esos escenarios realistas.

Arquitectónicamente es una red neuronal de paso de mensajes (message-passing neural network) con codificador y decodificador de 3 bloques cada uno, tamaño oculto de 128 y 48 vecinos por residuo, con solo 1,67 millones de parámetros. Es un modelo diminuto en comparación con los LLM, pero altamente especializado y eficiente para su tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de paso de mensajes (MPNN) con codificador/decodificador autoregresivo sobre grafo de vecinos espaciales |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del numero de residuos de la proteina; sin limite fijo documentado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo representa cada residuo como un nodo en un grafo de vecinos espaciales (48 vecinos por residuo) y codifica la geometría del esqueleto mediante bloques de paso de mensajes. El decodificador genera residuos en un orden causal muestreado, lo que permite condicionar cada aminoácido en los ya generados. Soporta posiciones fijas, identidades ligadas, restricciones por posición y perfiles de secuencia.

Esta variante concreta (noise010) se entrenó con ruido gaussiano de 0,10 Å añadido a las coordenadas del backbone durante el entrenamiento, como estrategia de aumento de datos y regularización. El modelo base sigue el esquema de ProteinMPNN original: entrenamiento sobre estructuras del PDB con esqueleto completo (átomos N, CA, C, O). No se dispone de información detallada sobre el número exacto de tokens/estructuras de entrenamiento ni sobre el uso de RLHF/DPO (no aplica en este dominio). La innovación principal es la variante con ruido, que mejora la robustez frente a estructuras imperfectas.

## Capacidades

- Diseño de secuencias de proteínas condicionado a esqueleto fijo (*inverse folding*).
- Puntuación de secuencias existentes mediante log-verosimilitud negativa (NLL) en nats por residuo.
- Soporte de posiciones fijas, identidades ligadas y restricciones específicas por posición.
- Soporte de perfiles de secuencia para sesgar el diseño.
- Decodificación autoregresiva con orden causal muestreado (múltiples órdenes para scoring).
- Integración con pipeline de *design and packing* para generar coordenadas de cadenas laterales.
- No soporta tool calling, agentes ni capacidades multilingües (dominio biológico).

## Casos de uso

- **Diseño de proteínas de novo**: dado un backbone generado por un modelo de difusión (p. ej. RFdiffusion), ProteinMPNN genera secuencias compatibles que luego se validan con AlphaFold o experimentación.
- **Rediseño de superficies proteicas**: fijando el núcleo y permitiendo variación en superficie, se optimizan propiedades como solubilidad o unión a ligandos.
- **Scoring de variantes**: puntuar mutaciones o secuencias candidatas mediante NLL para priorizar experimentos.
- **Ingeniería de enzimas**: rediseño de sitios activos manteniendo el plegamiento global.
- **Diseño de anticuerpos y binders**: generación de CDRs sobre esqueletos fijos de inmunoglobulinas.
- **Robustez frente a estructuras experimentales**: la variante noise010 es adecuada cuando el backbone proviene de crio-EM o cristalografía de resolución limitada.
- **Pipelines de design-and-pack**: combinación con el MPNN Packer de OFoldX para obtener estructuras completas con cadenas laterales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo (1,67 M de parámetros); el consumo real depende del tamaño de la proteína y del grafo de vecinos.
- GPU recomendadas: cualquier GPU moderna; no requiere A100/H100. Una RTX 3060 o superior es suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU para proteínas de tamaño moderado.
- Opciones de despliegue: librería `ofoldx` (pip install ofoldx); no compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; típicamente del orden de segundos por proteína en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinMPNN noise010 (este) | 1,674 M | N, CA, C, O | 0,10 Å | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN original (dauparas) | ~1,7 M | N, CA, C, O | 0 Å | MIT (repo original) | GitHub |
| SolubleMPNN noise010 | 1,674 M | N, CA, C, O | 0,10 Å | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN CA-only noise010 | 1,642 M | Solo CA | 0,10 Å | AGPL-3.0 | Hugging Face (oteam) |

## Limitaciones y advertencias

- Implementación no oficial: el equipo original de ProteinMPNN no escribió esta model card ni validó esta variante.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; revisar compatibilidad antes de uso comercial o integración en productos propietarios.
- Requiere la librería `ofoldx` para su uso; no es un modelo estándar de transformers.
- Solo diseña secuencias para esqueleto fijo; no genera estructura.
- El ruido de 0,10 Å puede reducir la precisión en backbones perfectos sintéticos frente al modelo sin ruido.
- Sin datos publicados de benchmarks para esta variante concreta.
- Riesgo de secuencias no plegables o no funcionales; se recomienda validación computacional (AlphaFold) y experimental.
- Sin soporte de cuantización documentado.
- No aplica a tareas de NLP ni a dominios fuera del diseño de proteínas.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/proteinmpnn-noise010
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código OFoldX (proteinmpnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería OFoldX: https://ofoldx.valtech.ai/
- Variante base: https://huggingface.co/oteam/proteinmpnn
- Variante noise002: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante noise020: https://huggingface.co/oteam/proteinmpnn-noise020
- Variante noise030: https://huggingface.co/oteam/proteinmpnn-noise030
- SolubleMPNN: https://huggingface.co/oteam/solublempnn
- CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
