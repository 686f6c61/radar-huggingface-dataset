# Xylolabs/Qwen2.5-14B-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tensix-BFP8 es una cuantización del modelo Qwen2.5-14B de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. El modelo emplea block floating point (BFP8 y BFP4), un formato nativo del hardware Tensix, en lugar de las cuantizaciones habituales de enteros (GPTQ, AWQ) o de llama.cpp. Se distribuye como pesos safetensors con metadatos de cuantización por capa y scripts de empaquetado para tt-metal y ttnn.

El modelo base es un transformer denso de 14.770.033.664 parámetros (~14,8 mil millones), con licencia Apache 2.0 y entrenado principalmente en inglés. Esta versión conserva la plantilla de chat del modelo base, pero es el modelo preentrenado: no está ajustado por instrucciones, por lo que su uso natural es la continuación de texto y el ajuste fino posterior.

Su relevancia radica en que ofrece una ruta de despliegue de un LLM de 14B sobre aceleradores Tensix con pérdida de calidad medida y documentada: la variante BFP8 presenta un KL medio de 0,00178 frente a BF16, mientras que BFP4 sube a 0,08835. El repositorio incluye ambas variantes y scripts de verificación de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b); también se referencia Q4_K_M de llama.cpp como comparativa |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantización por capa (quant4.json, model.safetensors.index.json) y scripts pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B original: un transformer denso con atención por cabezas y capas MLP estándar. Xylolabs no reentrena el modelo; aplica cuantización post-entrenamiento en formato block floating point, que agrupa valores en bloques con un exponente compartido y mantiene la mantisa en bfloat. En la variante BFP8 se cuantizan atención y MLP a bfloat8_b y el resto permanece en bf16; en BFP4, las proyecciones gate y up del MLP pasan a bfloat4_b, atención y down_proj a bfloat8_b, y el resto a bf16.

El proceso de cuantización se documenta con una métrica de divergencia: KL medio sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). BFP8 alcanza 0,00178 de KL frente a BF16, mientras que BFP4 llega a 0,08835 y Q4_K_M de llama.cpp a 0,07985. El repositorio incluye scripts para empaquetar matrices en tensores ttnn con layout TILE y verificar la ida y vuelta de valores empaquetados. No se detallan datos de entrenamiento propios, ya que se heredan del modelo base Qwen2.5-14B.

## Capacidades

- Generación de texto y continuación de texto: es un modelo preentrenado, no ajustado por instrucciones.
- Razonamiento y conocimiento general heredados de Qwen2.5-14B.
- Generación de código y matemáticas, en la medida en que el modelo base las soporta.
- Capacidades multilingües limitadas: la model card declara únicamente inglés, aunque la evaluación KL incluye coreano.
- No se documenta soporte de tool calling ni function calling en esta ficha.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- Compatibilidad con el ecosistema Tenstorrent: tt-metal, ttnn y tt-forge, con empaquetado por capas y verificación de precisión.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está pensado para ejecutarse sobre NPU Tensix mediante ttnn, con pesos ya empaquetados en bfloat8_b o bfloat4_b, lo que evita conversiones manuales en producción.
- Ajuste fino específico de dominio: al ser un modelo preentrenado, sirve como base para fine-tuning supervisado o DPO sobre datos propios, partiendo de una cuantización con pérdida de calidad medida.
- Generación de texto a gran escala en inglés: continuación de documentos, resúmenes extractivos o generación de borradores donde no se requiere instrucción explícita.
- Evaluación de precisión de cuantizaciones: los scripts verify_grid.py y pack_tensix.py permiten comparar la fidelidad de BFP8 y BFP4 frente a BF16 en un pipeline concreto.
- Investigación en formatos block floating point: el repositorio y el código tensix-bfp-gptq sirven para estudiar el impacto de BFP4/BFP8 en la calidad del modelo con métricas KL reproducibles.
- Prototipado en entornos con memoria limitada: la variante BFP4 ocupa 13,756 GB empaquetada frente a 29,54 GB en BF16, lo que facilita pruebas en dispositivos con DRAM reducida.
- Servicio de inferencia en inglés sobre aceleradores Tensix: integrable mediante transformers con device_map y, en producción, con el stack tt-metal.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BF16 (Qwen2.5-14B) | 29,54 | 0 |
| BFP8 (atención y MLP) | 17,154 | 0,00178 |
| BFP4 (gate/up en bfloat4_b) | 13,756 | 0,08835 |
| Q4_K_M (llama.cpp) | 8,988 | 0,07985 |

La métrica KL se calcula sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 requiere unos 17,2 GB empaquetados; BFP4 unos 13,8 GB; BF16 de referencia, 29,5 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent con soporte tt-metal y ttnn; no está pensado para GPU convencional, aunque los pesos pueden cargarse en transformers con dtype bfloat16 y device_map.
- GPU de consumo: no se documenta compatibilidad ni rendimiento en GPUs consumer; el formato BFP no es nativo de CUDA.
- Opciones de despliegue: ttnn (empaquetado con pack_tensix.py), transformers para carga y pruebas, y tt-forge como parte del stack.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Tensix-BFP8 (este) | 14,77 B | no disponible | BFP8 / BFP4 | Apache 2.0 | Hugging Face, 171 descargas |
| Qwen2.5-14B (base) | 14,77 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B cuantizado Q4_K_M (llama.cpp) | 14,77 B | no disponible | Q4_K_M | Apache 2.0 | llama.cpp |
| Otras cuantizaciones GPTQ/AWQ de Qwen2.5-14B | 14,77 B | no disponible | 4-8 bits | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de tareas para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo preentrenado: no está ajustado por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin fine-tuning.
- Idiomas: la model card declara solo inglés; el rendimiento en castellano no está evaluado.
- Pérdida de calidad en BFP4: el KL de 0,08835 es superior al de Q4_K_M (0,07985), por lo que BFP4 no es necesariamente mejor que una cuantización de 4 bits convencional en fidelidad.
- Dependencia de hardware: el formato BFP es específico de Tensix; fuera de ese stack requiere conversión y pierde su ventaja.
- Riesgo de alucinación: inherente al modelo base, no mitigado en esta versión.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de NOTICE y LICENSE.
- El repositorio tiene 171 descargas y 0 likes, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
