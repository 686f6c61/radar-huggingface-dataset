# rbc33/Uni-Merge-Qwen4-35B-A3B-General-10in1-Basalt

## Resumen

`Uni-Merge-Qwen4-35B-A3B-General-10in1-Basalt` es un empaquetado en formato `.basalt` del modelo fusionado `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, publicado por el usuario rbc33 con el objetivo de ejecutarlo en local mediante el motor Basalt sobre GPU NVIDIA Blackwell. El modelo subyacente es una fusión, sin reentrenamiento, de diez especialistas sobre el checkpoint base `Qwen/Qwen4-35B-A3B` mediante la técnica Uni-Merge / CalibFlow.

La arquitectura declarada es `qwen4exp`, un transformer Sparse-MoE multimodal con torre de visión y capa MTP (multi-token prediction), que también procesa entradas de imagen y texto (`image-text-to-text`). El repositorio ocupa 35,1 GB y se distribuye bajo licencia Apache 2.0 heredada del modelo fusionado de origen.

Su relevancia actual es práctica: no aporta un nuevo entrenamiento, sino una conversión directa desde los `.safetensors` BF16 originales a un único archivo `.basalt` que integra pesos, tokenizador, capa MTP y torre de visión, con cuantización `iq4_nl` para la tabla PLE / n-gram y un servidor compatible con las API de OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (Sparse-MoE multimodal, con torre de visión y capa MTP) |
| Parametros totales | 35B (según el identificador del modelo; dato exacto no disponible en la model card) |
| Parametros activos | 3B (según el identificador `35B-A3B`; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `iq4_nl` para la tabla PLE / n-gram (empaquetado `.basalt`); checkpoint de origen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (único archivo); origen en `.safetensors` BF16 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos dispersa (Sparse-MoE) multimodal de la familia Qwen4, denominada `qwen4exp` en el empaquetado. Incluye tres componentes diferenciales respecto a un transformer denso convencional: una capa MTP (multi-token prediction, usada habitualmente para decodificación especulativa), una torre de visión que habilita la entrada de imágenes junto a texto y una tabla PLE (probablemente embeddings posicionales aprendidos) cuantizada en `iq4_nl`. Los anchos de cada sección se leen directamente del `config.json` del checkpoint, por lo que el conversor no necesita `--sections-from` de un pack NVFP4 distinto.

En cuanto al entrenamiento, el dato clave es que este checkpoint no se ha reentrenado: es el resultado de una fusión de pesos (model merging) de diez especialistas sobre `Qwen/Qwen4-35B-A3B` mediante Uni-Merge / CalibFlow. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo RLHF o DPO. La conversión a `.basalt` se realizó con `tools/convert/convert.py` de Basalt directamente sobre los `.safetensors` BF16 originales.

## Capacidades

- Generación de texto multimodal: procesamiento conjunto de imagen y texto (`image-text-to-text`), con torre de visión incluida en el empaquetado.
- Razonamiento y generación de código: capacidades esperables de la familia Qwen4, aunque no se detallan en la model card.
- Decodificación predictiva: la capa MTP incluida en el archivo puede habilitar decodificación especulativa en el motor Basalt.
- Servidor de inferencia compatible con las API de OpenAI y Anthropic: permite integración como drop-in replacement en clientes existentes.
- Ejecución local sobre NVIDIA Blackwell con el motor Basalt.
- Capacidades multilingües, tool calling y agentes: no confirmadas en la información disponible.

## Casos de uso

- Despliegue local en estaciones con GPU Blackwell: el archivo `.basalt` único y el servidor `basalt serve` permiten servir el modelo en local sin infraestructura de nube, útil para entornos con requisitos de privacidad.
- Integración como backend compatible con OpenAI/Anthropic: al exponer las mismas rutas de API, permite sustituir proveedores externos en aplicaciones existentes cambiando únicamente la URL base y el nombre del modelo.
- Inferencia multimodal de documentos: la torre de visión incluida permite analizar capturas, diagramas o imágenes de texto en pipelines de extracción de información.
- Investigación en técnicas de model merging: el checkpoint es un caso concreto y reproducible de fusión de diez especialistas con Uni-Merge / CalibFlow, útil para evaluar el impacto de la fusión frente al modelo base.
- Pruebas de cuantización híbrida: combina pesos del checkpoint con una tabla PLE / n-gram en `iq4_nl`, lo que sirve para medir la degradación de calidad introducida por esa cuantización específica.
- Evaluación de decodificación especulativa: la capa MTP empaquetada permite comparar throughput con y sin predicción multi-token en Basalt.
- Prototipado rápido de asistentes sobre GPU consumer o workstation: al ser una mezcla dispersa con 3B de parámetros activos, el coste por token es menor que el de un modelo denso de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 35,1 GB, por lo que la inferencia completa requiere al menos del orden de 35-40 GB de VRAM si los pesos se cargan íntegros; no se detalla el reparto exacto entre memoria de GPU y sistema.
- GPU recomendadas: NVIDIA Blackwell (requisito explícito del empaquetado). No se especifican modelos concretos como B100, B200 o RTX 5090.
- GPU consumer: no confirmado; el requisito de arquitectura Blackwell y el tamaño del archivo condicionan qué tarjetas pueden ejecutarlo.
- Opciones de despliegue: motor Basalt (`basalt serve`), con servidor HTTP compatible con OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-Basalt (este) | 35B totales / 3B activos (según identificador) | no disponible | `.basalt` | Apache 2.0 | Hugging Face, requiere motor Basalt |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales / 3B activos (según identificador) | no disponible | `.safetensors` BF16 | Apache 2.0 | Hugging Face, compatible con motores estándar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (según identificador) | no disponible | no disponible | no disponible | Hugging Face, punto de partida de la fusión |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Riesgo de degradación por fusión de pesos: al combinar diez especialistas sin reentrenamiento, las capacidades pueden degradarse o solaparse de forma no uniforme; no se aportan evaluaciones que lo cuantifiquen.
- Cuantización parcial en `iq4_nl`: la tabla PLE / n-gram está cuantizada a 4 bits, lo que puede introducir pérdida de precisión frente al checkpoint BF16.
- Dependencia del motor Basalt y de GPU Blackwell: el archivo `.basalt` no es portable a otros motores de inferencia y exige hardware NVIDIA Blackwell.
- Sin datos de idiomas: no se confirma el soporte multilingüe, en particular el rendimiento en castellano.
- Sin datos de contexto ni de licencia del modelo base: la longitud de contexto efectiva no está documentada y el licenciamiento de `Qwen/Qwen4-35B-A3B` no se indica en la model card.
- Repositorio recién creado con 0 descargas y 0 likes: no hay validación de la comunidad sobre su funcionamiento.
- Riesgo de alucinación: inherente a modelos de lenguaje generativos; no se documentan mitigaciones específicas.
- Uso comercial: permitido en principio por la licencia Apache 2.0 heredada, pero conviene verificar la licencia del modelo base antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbc33/Uni-Merge-Qwen4-35B-A3B-General-10in1-Basalt
- Modelo fusionado de origen: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor y conversor Basalt: https://github.com/jesdga95/basalt
