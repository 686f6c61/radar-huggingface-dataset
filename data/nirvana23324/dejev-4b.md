# Nirvana23324/DeJev-4B

## Resumen

DeJev-4B es un modelo multimodal discriminativo de 4.444.888.576 parámetros desarrollado por Nirvana23324, especializado en verificación de acciones GUI: recibe una captura de pantalla previa a una acción, una captura posterior y una descripción breve del propósito de la acción, y devuelve una decisión binaria (sí/no) junto con una puntuación de margen utilizable para priorizar casos inciertos. Resuelve la pregunta "¿la acción GUI logró realmente su propósito?" a partir de cambios visibles de estado, en un contexto de automatización de agentes de ordenador donde los agentes ejecutan acciones pero no pueden confirmar su éxito sin un verificador externo.

El modelo parte de dos bases: la pila de lenguaje de mindlab-research/MJev-Spatial-4B y la pila visual de Qwen/Qwen3.5-4B. La arquitectura no es un modelo generativo al uso: prescinde de la cabeza de vocabulario y emplea una lectura nativa Q/K que emite logits en el orden yes, no, unknown. Se distribuye como un único archivo `model.safetensors` de 10.189.392.720 bytes que integra el codificador visual, el fusionador visual, el modelo de lenguaje y la lectura Q/K, sin adaptadores separados ni descarga de base adicional.

Es relevante ahora porque ofrece un verificador integrado de éxito/fallecimiento de acciones para agentes GUI con licencia Apache 2.0, entrenado sobre ejecuciones controladas de navegador y ejemplos emparejados de GUI móvil, y con un mecanismo de margen que permite abstenerse en los casos de baja confianza mediante un umbral ajustado sobre datos de validación propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con lectura discriminativa Q/K nativa (sin cabeza de generación de vocabulario); pila visual congelada + pila de lenguaje adaptada |
| Parametros totales | 4.444.888.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16 y FP32; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` único, 10.189.392.720 bytes) |

Datos adicionales: la pila visual congelada cuenta con 333.514.240 parámetros. El entrenamiento actualizó 44.616.704 parámetros mediante LoRA (rango 16, alfa 32) en 241 proyecciones de 31 bloques retenidos, más actualizaciones densas en la lectura Q/K. Cinco tensores Q/K entrenados se mantienen en FP32. El archivo tiene SHA-256 `c14eb4ea06f55620026e2af8f98d25dc7dd54d341131abb126bcaa51db2dc03c`. El repositorio ocupa 10,2 GB.

## Arquitectura y entrenamiento

DeJev-4B combina una pila visual derivada de Qwen3.5-4B con una pila de lenguaje inicializada desde MJev-Spatial-4B. El modelo procesa dos vistas (captura previa y captura posterior) con formulaciones de pregunta distintas y presupuestos máximos de 384 y 672 tokens de imagen por captura. Cada vista devuelve logits en el orden yes, no, unknown; la decisión se toma por la media del margen yes menos no entre vistas (positivo implica sí), y el valor absoluto del margen ordena la confianza, aunque no está calibrado. Ejecuta también un logit unknown, incluido solo a efectos de inspección. No existe cabeza de generación de vocabulario, por lo que un pipeline causal estándar no puede cargar esta lectura personalizada; la model card indica usar el wrapper incluido.

El release corresponde a la Fase 38, época 1 (12K época 3 seguido de 72K época 1). La etapa de 72K empleó 84.000 presentaciones de ejemplo en 658 pasos de optimizador. Los datos de entrenamiento provienen de ejecuciones controladas de navegador y ejemplos emparejados de GUI móvil, incluidas etiquetas débiles. El objetivo combinaba clasificación de candidatos y ranking por pares. Las proyecciones fusionadas almacenan BF16 de la matriz congelada más el doble del producto de bajo rango, acumulado en FP32; el resto de parámetros de lenguaje conserva precisión de origen.

## Capacidades

- Verificación binaria de éxito de acciones GUI a partir de captura previa, captura posterior y una descripción textual de propósito.
- Emisión de un margen (yes menos no) para ranking de confianza y abstención por umbral.
- Inspección de un logit `unknown` adicional además de yes/no.
- Preguntas visuales sobre cambios de estado visibles en dos vistas emparejadas.
- Procesamiento multimodal con presupuesto de tokens de imagen diferenciado por vista (384 y 672 tokens por captura).
- Soporte de múltiples decisiones cargando el modelo una sola vez desde el directorio local.
- Autoselección de dispositivo CUDA o CPU en el wrapper.
- No dispone de capacidades generativas de texto, tool calling, function calling, agentes, matemáticas, código generativo ni modo de razonamiento con etiquetas think.

## Casos de uso

- Validación de agentes GUI en producción: antes de ejecutar el siguiente paso de un agente que opera un navegador o un escritorio, DeJev-4B comprueba si la acción anterior cumplió su propósito (`Display Painting references.md as the open file`) y permite al agente reintentar o escalar sin depender solo de su propia autoevaluación.
- Enrutamiento con abstención en automatizaciones de navegador: el margen permite seleccionar un umbral sobre datos de validación propios y deferir a revisión humana los casos de margen bajo, elevando la precisión en la parte automatizada.
- Integración en pipelines de CI/CD para pruebas de aplicaciones web: tras cada paso de un script de navegador (abrir un archivo, cambiar de pestaña, aplicar un filtro), el verificador confirma el cambio visible en pantalla y falla el test si no se produjo.
- Auditoría de ejecuciones de agentes de ordenador: los registros de capturas previas y posteriores se pueden reanotar en lote con la etiqueta de éxito y un margen de confianza, útil para medir la tasa real de acciones exitosas de un agente.
- Selección de candidatos en datasets de refuerzo o preferencia para acciones GUI: el ranking por margen permite ordenar pares (acción con éxito frente a fallida) para construir datos de entrenamiento o de recompensa.
- Verificación en flujos de automatización móvil: la model card cita ejemplos emparejados de GUI móvil; el modelo puede comprobar si una acción táctil abrió el destino esperado frente a una acción que solo localizó el elemento sin activarlo.
- Prefiltro de transiciones de estado en sistemas de grabación y reproducción de demostraciones: reduce la intervención manual al etiquetar automáticamente las transiciones exitosas y señalar las dudosas para revisión.

## Benchmarks y rendimiento

Resultados históricos del checkpoint sin fusionar, publicados en la model card. Los conjuntos de regresión se inspeccionaron durante el desarrollo; Q-Reflector usa entradas adaptadas de un solo paso; OSReward-Action y MJB-Action son subconjuntos equilibrados del proyecto. Los autores advierten de que estas cifras no representan una evaluación independiente del archivo fusionado y que el redondeo a BF16 puede cambiar los resultados, especialmente cerca de la frontera de decisión.

| Conjunto | Pares | Exactitud equilibrada | AUROC de error | Exactitud con 75 % de cobertura |
|---|---:|---:|---:|---:|
| GUI-Reflection AV | 1.206 | 88,47 | 85,53 | 95,80 |
| Q-Reflector | 1.082 | 80,22 | 73,28 | 86,45 |
| Controlled GUI | 1.000 | 99,90 | 100,00 | 100,00 |
| OSReward-Action (subconjunto original) | 168 | 96,43 | 78,81 | 98,41 |
| MJB-Action | 168 | 96,43 | 95,78 | 100,00 |
| Media no ponderada | 3.624 | 92,29 | 86,68 | 96,13 |

## Requisitos de hardware

- Peso del archivo de pesos: 10,2 GB, con mezcla de BF16 y FP32 (cinco tensores Q/K entrenados en FP32).
- Inferencia en GPU con soporte BF16 recomendada; la inferencia en CPU usa operaciones FP32 y es más lenta, según la model card.
- VRAM estimada: no disponible de forma explícita; el tamaño del archivo (10,2 GB) y la pila de 4.444.888.576 parámetros sitúan la carga completa por encima de los 10 GB.
- GPU recomendadas: no disponible; la model card solo exige una GPU compatible con BF16 para inferencia GPU.
- Cabe en GPU de consumo: no disponible (la model card no confirma tamaños concretos; los repositorios de 10 GB con parte en FP32 no encajan en tarjetas de 8 GB sin cuantización, que no está documentada).
- Opciones de despliegue: wrapper Python propio `dejev.py` con la clase `DeJev4B` y el cargador desde directorio local; requiere Python 3.11 o 3.12 y un entorno limpio, con `huggingface_hub>=1.5,<2` para la descarga. Un pipeline causal estándar no puede cargar la lectura Q/K personalizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeJev-4B | 4.444.888.576 | no disponible | Verificación de acciones GUI en dos capturas | Apache 2.0 | Hugging Face |
| MJev-Spatial-4B | no disponible | no disponible | Visión-espacial y decisión GUI (inicialización del lenguaje) | no disponible | Hugging Face (`mindlab-research`) |
| Qwen3.5-4B | no disponible | no disponible | Modelo base multimodal (aporta la pila visual) | no disponible | Hugging Face (`Qwen`) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible comparar cifras de benchmarks.

## Limitaciones y advertencias

- Solo verifica cambios visibles de estado: no puede establecerse por capturas el éxito en back-end, los efectos retardados ni eventos fuera del viewport.
- La puntuación de margen no está calibrada; cualquier umbral debe seleccionarse sobre datos de validación propios antes de automatizar decisiones.
- Los resultados publicados corresponden al checkpoint sin fusionar y los conjuntos de regresión se inspeccionaron durante el desarrollo; no constituyen una evaluación independiente.
- El redondeo a BF16 del archivo fusionado puede alterar puntuaciones, sobre todo cerca de la frontera de decisión.
- El logit `unknown` solo se incluye para inspección y no forma parte de la decisión.
- Modelo solo en inglés; el propósito textual debe redactarse en inglés.
- No es un modelo generativo: no genera texto ni admite tool calling, agentes o razonamiento por pasos; cargarlo con pipelines causales estándar falla.
- Requiere el wrapper propio; no hay adaptadores separados ni base que descargar, pero sí dependencias específicas (Python 3.11/3.12, `huggingface_hub>=1.5,<2`).
- Licencia Apache 2.0 en el modelo, con términos y avisos de origen en `NOTICE.upstream`; el wrapper original del proyecto se rige por `LICENSE.code`. Debe revisarse el aviso de origen, que menciona familias de modelos adicionales.
- Registro de Hugging Face recién creado (0 descargas, 0 likes), sin validación independiente de la comunidad.
- El encabezado de la model card declara la pila visual como Qwen3.5, mientras que el aviso de origen histórico menciona familias adicionales; conviene comprobar las condiciones de atribución antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nirvana23324/DeJev-4B
- Repositorio de código, protocolos de evaluación y ablaciones: https://github.com/saber23324/DeJev-4B
- Notas de datos de entrenamiento: https://github.com/saber23324/DeJev-4B/blob/main/docs/DATA.md
- Modelo base de lenguaje y procesador: https://huggingface.co/mindlab-research/MJev-Spatial-4B/tree/34dd2fd4ae00ae97e7e4cec028668dcc2fbf0190
- Implementación de decisión ascendente MJev-Spatial: https://github.com/Fr0zenCrane/MJev-Spatial
- Modelo base visual: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
