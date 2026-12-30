# vwdubb/Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt es un empaquetado en formato `.basalt` del modelo Muse-Glimmer-1.5-30B en su variante "uncensored" publicada por el usuario `spellbreak`, cuantizada en NVFP4 y distribuida por `vwdubb`. El modelo subyacente es un transformer denso de 30.000 millones de parámetros desarrollado originalmente por Meta, con una torre de visión adicional que le permite aceptar entradas de texto, imagen y vídeo. Sobre la versión BF16 original se aplicó una consolidación de adaptadores LoRA únicamente en los módulos de atención (208 proyecciones q/k/v/o repartidas en 52 capas) para eliminar restricciones de contenido, y posteriormente se cuantizó a NVFP4 con NVIDIA Model Optimizer.

El pack añade dos elementos diferenciales respecto a la publicación original: un drafter DFlash 2 de decodificación especulativa incluido en el propio fichero y una integración con el motor de inferencia Basalt (versión ≥ 0.10.0, arquitectura `museglimmer`). La ventana de contexto declarada alcanza 1.048.576 tokens, lo que sitúa al modelo en la categoría de contexto largo, y el tamaño total del artefacto es de 19,3 GB (17,95 GiB de pesos GGUF embebidos). Su relevancia actual radica en que combina cuantización de cuatro bits en formato NVFP4, decodificación especulativa nativa y capacidades multimodales en un único fichero servible con un solo comando, algo poco habitual en modelos de 30B abiertos.

El modelo se publica bajo licencia Apache-2.0, heredada de la release de Meta y del repositorio de spellbreak, lo que permite uso comercial sin restricciones adicionales más allá de las condiciones de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`museglimmer`), con torre de visión; 52 capas y 208 proyecciones de auto-atención (q/k/v/o) |
| Parametros totales | 30.000 millones (nominal, según el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de NVIDIA Model Optimizer); KV cache en int8 (recomendado), fp8 o nvfp4 |
| Idiomas soportados | No disponible (la model card no declara la lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor de 7 secciones: tokenizer, GGUF de 17,95 GiB y metadatos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 52 capas con atención completa, sin mezcla de expertos ni componentes de estado recurrente. La peculiaridad relevante del pack es que la edición de comportamiento se realizó mediante un adaptador LoRA con rango `r=32` y `lora_alpha=32` (factor de escala `alpha/r = 1.0`), que se fusionó exclusivamente sobre los tensores de atención. Para cada proyección editada se calculó `delta = lora_B @ lora_A` y se aplicó `W' = W + delta` directamente sobre los tensores NVFP4 de Meta, re-codificando el resultado en la retícula NVFP4 original. Los 208 tensores afectados son los únicos modificados; el resto de pesos, las escalas, la configuración y la torre de visión son idénticos byte a byte a la release de Meta, lo que se verificó con `convert.py --verify` (2.931 tensores byte-idénticos y todas las secciones SHA-256 correctas).

La magnitud del delta LoRA es coherente con las estadísticas de fusión documentadas por spellbreak, con un delta relativo medio aproximado de 0,015. El modelo incluye además un drafter DFlash 2 de Meta para decodificación especulativa, activado por defecto (`--spec 16`, desactivable con `--spec 0`), donde el modelo objetivo verifica cada borrador generado. No se dispone de información sobre el corpus de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO en la modelación original; la model card del pack no aborda esos detalles y únicamente describe el proceso de cuantización y fusión del adaptador.

## Capacidades

- Generación de texto en una ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Entrada multimodal: texto, imagen y vídeo mediante `--vision dynamic`.
- Decodificación especulativa integrada con drafter DFlash 2, con hasta 16 tokens de borrador por paso.
- Uso en modo servidor con `basalt serve --model Muse-Glimmer-1.5-30B-Spellbreak-NVFP4.basalt`.
- Comportamiento sin filtrado de contenido ("uncensored") por efecto de la fusión LoRA sobre las proyecciones de atención.
- Muestreo recomendado: temperatura 1.0, top_p 0.95, top_k 64.
- No se declara soporte explícito de tool calling ni de flujos de agentes en la model card; no disponible.

## Casos de uso

- **Análisis de documentos extensos**: con una ventana de hasta 1.048.576 tokens, el modelo puede ingerir contratos, expedientes o bases de código completas sin necesidad de trocear el contexto. Es adecuado para tareas de resumen estructural, extracción de cláusulas y búsqueda semántica sobre documentos de cientos de miles de palabras.
- **Procesamiento de vídeo e imagen con descripción textual**: la torre de visión habilita pipelines de anotación automática de vídeo, moderación visual con salida textual o accesibilidad (descripciones largas y consistentes con el contexto conversacional), algo que modelos de texto puro no pueden hacer.
- **Generación de texto de ficción y contenido sin censura**: dado el carácter "uncensored" de la edición, encaja en escenarios de escritura creativa donde se requieren salidas no filtradas, manteniendo control de calidad mediante el nivel de esfuerzo de razonamiento.
- **Servicio de alta concurrencia en una sola GPU**: un modelo denso de 30B en NVFP4 cabe en una tarjeta de 24–48 GB, y con el drafter DFlash 2 activado incrementa el throughput en generación autoregresiva. Se usaría con `basalt serve` y KV cache en int8 para atender múltiples peticiones simultáneas.
- **Análisis de conversaciones multirronda con historial muy largo**: útil en atención al cliente o soporte técnico donde el contexto acumulado supera los 100.000 tokens y el modelo debe mantener coherencia sin perder referencias anteriores.
- **Exploración e investigación sobre cuantización NVFP4**: el pack sirve como referencia reproducible para estudiar la interacción entre fusión de LoRA y re-codificación NVFP4, con diagnóstico de deltas y verificación por SHA-256 documentada.
- **Razonamiento multimodal con cadena explícita**: los niveles `high` y `xhigh` permiten tareas de análisis de imágenes o vídeo con justificación paso a paso, por ejemplo inspección de escenas o interpretación de diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no reporta puntuaciones en MMLU, HumanEval, GSM8K ni en ningún otro conjunto de evaluación, ni del modelo base de Meta ni del resultado tras la fusión LoRA o la cuantización NVFP4.

## Requisitos de hardware

- **VRAM para inferencia**: el fichero pesa 19,3 GB; los pesos NVFP4 embebidos ocupan 17,95 GiB. Con KV cache en int8 y ventana de contexto reducida cabe en GPUs de 24 GB; para ventanas grandes (a partir de unos 128.000 tokens) se necesita 48 GB o más.
- **GPU recomendadas**: H100, H200 o A100 de 80 GB para contexto completo; RTX 6000 Ada (48 GB) o L40S como opción de una tarjeta para producción; RTX 4090 de 24 GB para contexto acotado.
- **Consumer GPU**: sí, cabe en RTX 4090 y en RTX 3090 de 24 GB si se limita la longitud de contexto y se usa KV cache int8.
- **Modos de despliegue**: motor Basalt ≥ 0.10.0 con `basalt serve`. Dos opciones de distribución: una tarjeta (`--gpu-mode split` desactivado) o reparto entre varias (`--gpu-mode split`). No hay modo peer.
- **Decodificación especulativa**: drafter DFlash 2 incluido, activado por defecto (`--spec 16`), con una sobrecarga adicional mínima de VRAM para el drafter.
- **KV cache**: `int8` recomendado, con `fp8` y `nvfp4` como alternativas.
- **Latencia y throughput**: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt | 30B (denso) | 1.048.576 | NVFP4 | Apache-2.0 | Basalt ≥ 0.10.0 |
| Muse-Glimmer-1.5-30B-uncensored (spellbreak) | 30B (denso) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B (denso) | no disponible | NVFP4 | Apache-2.0 | Hugging Face |

El modelo base de Meta y la versión sin censura de spellbreak comparten arquitectura y tamaño; el pack Basalt se diferencia por el contenedor, la integración del drafter y la configuración de servido. Los datos sobre contexto de las dos variantes originales no aparecen en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no hay evaluación publicada de sesgos ni de robustez; la edición "uncensored" fusiona el adaptador únicamente sobre las proyecciones de atención, por lo que el resto de la distribución aprendida permanece igual que en el modelo de Meta, y la eliminación de filtros no implica eliminación de sesgos subyacentes.
- **Alucinación**: no se dispone de tasas de alucinación medidas. Los modelos con contexto extremadamente largo (1M tokens) tienden a degradar su fidelidad cuando la ventana está muy saturada, aunque no hay datos específicos de este modelo.
- **Idiomas**: la model card no declara la cobertura idiomática; no se puede asumir buen rendimiento en castellano ni en otros idiomas sin evaluación previa.
- **Licencia**: Apache-2.0 permite uso comercial, pero la model card incluye un `USAGE_POLICY.md` de spellbreak que el despliegue debería revisar antes de producción. El pack no está afiliado a spellbreak, Meta ni a los autores de Basalt.
- **Dependencia del runtime**: los pesos solo se pueden servir con el motor Basalt (arquitectura `museglimmer`, versión ≥ 0.10.0); no hay formato GGUF estándar, ni compatibilidad declarada con llama.cpp, vLLM, Ollama o TGI.
- **Decodificación especulativa**: se encuentra activada por defecto; en entornos con restricciones de memoria conviene desactivarla con `--spec 0`, aunque se pierde la ganancia de throughput.
- **Estado de la publicación**: una sola descarga relevante documentada (2.250 descargas, 1 like) y publicación reciente (diciembre de 2026), por lo que la comunidad apenas ha validado la calidad del modelo resultante.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt
- Repositorio del adaptador base (spellbreak): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base cuantizado de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Basalt: https://github.com/jesdga95/basalt
