# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3000.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. El modelo está especializado en el entorno WebShop, un banco de pruebas de compras en línea donde un agente debe navegar por un catálogo de productos y ejecutar acciones para completar objetivos sintéticos. El entrenamiento combina una primera etapa sobre datos de modelo del mundo (world-model) y una segunda etapa de imitation learning sobre transiciones expertas.

El checkpoint publicado corresponde al paso 3.000 de una planificación de 5.248 pasos de la segunda etapa, es decir, es una instantánea intermedia y no el modelo final del entrenamiento. El nombre codifica la convención de nomenclatura del proyecto: benchmark (`webshop`), modelo base (`Llama-3.2-3B`), brazo experimental (`IWMreal`), tamaño de lote (`bs4`) y dos bloques de etapa (`WM.6215.6215` completada e `IL.3000.5248` en curso).

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB en safetensors, es un modelo de 3B parámetros orientado a investigación en agentes de decisión secuencial, no un modelo de propósito general. Su relevancia radica en documentar de forma reproducible (configuración, hashes de dataset y commit de git en `resume/`) un pipeline de entrenamiento de agentes con modelo del mundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento tiene dos etapas secuenciales. La primera, `WM.6215.6215`, entrena un modelo del mundo con 24.860 filas de transiciones (estado, acción) → siguiente observación, compuestas por transiciones expertas y por alternativas propuestas por Llama-3.2-3B-Instruct con sus resultados reales; se completó una época (6.215 pasos de 6.215). La segunda, `IL.3000.5248`, entrena con 15.678 filas expertas del dataset `osunlp/early-experience` (`webshop/expert_sft.jsonl`); el checkpoint publicado está en el paso 3.000 de 5.248 (0,77 épocas), por lo que es una instantánea intermedia. El estado del optimizador no se publica; `resume/` contiene la configuración exacta, hashes de dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio de compras en línea (WebShop): interpretar observaciones del entorno y emitir acciones.
- Modelado del mundo: predecir la siguiente observación dado un estado y una acción (etapa `WM`).
- Imitation learning de políticas expertas para tareas de navegación y selección de productos.
- Soporte de tool calling / function calling: no disponible explícitamente en la documentación; hereda las capacidades del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso en episodios de hasta 15 pasos (configuración de evaluación).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de decisión secuencial: usar el checkpoint como política base en WebShop para reproducir o comparar experimentos de world-model + imitation learning, aprovechando que la configuración y los hashes están versionados en `resume/`.
- Evaluación de pipelines de entrenamiento de agentes: emplear el modelo para validar la convención de nomenclatura y el flujo de dos etapas (world-model seguido de IL) en proyectos propios.
- Generación de datos sintéticos de transiciones: el modelo puede proponer acciones alternativas cuyo resultado real se registra para ampliar el dataset del modelo del mundo, tal como se hizo en la etapa `WM`.
- Análisis de curvas de aprendizaje: al ser una instantánea en el paso 3.000 de 5.248, permite estudiar el efecto del número de pasos sobre el rendimiento (success 25,8 y score 42,8 en la evaluación publicada).
- Prototipado de entornos de comercio electrónico simulado: integrar el modelo como agente en simuladores de compra para pruebas de concepto de búsqueda y selección de productos.
- Docencia y experimentación reproducible: servir como ejemplo documentado de ajuste fino completo de un modelo de 3B con LlamaFactory, bf16 y AdamW 8-bit paginado en un caso de agentes.

## Benchmarks y rendimiento

Evaluación en WebShop con 256 episodios (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos y temperatura 0,4, con los pesos en el paso 3.000 de 5.248:

| Metrica | Valor |
|---|---|
| Success rate | 25,8 |
| Score | 42,8 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 3,6B parámetros en bf16 se requieren aproximadamente 7-8 GB de VRAM solo para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría en GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100).
- Cabe en consumer GPU: previsiblemente sí en GPUs con 8 GB o más en cuantización de 8 bits, y en 4 bits con menos; no se documentan cuantizaciones publicadas.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser pesos safetensors de Llama 3.2, sería compatible con frameworks estándar (vLLM, TGI, llama.cpp tras conversión), pero no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3000.5248` | 3,6B | 4.096 | Agentes WebShop (world-model + IL) | llama3.2 | Hugging Face (28 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 128K (modelo base) | Propósito general | llama3.2 | Hugging Face |
| `osunlp/early-experience` (referencia de datos) | no disponible | no disponible | Dataset de transiciones WebShop | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros modelos especializados en WebShop en la información proporcionada.

## Limitaciones y advertencias

- Es una instantánea intermedia (paso 3.000 de 5.248): el rendimiento puede no representar el del modelo final del entrenamiento.
- Especialización estrecha: el ajuste está orientado a WebShop; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; al predecir observaciones del entorno puede generar transiciones incorrectas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el entrenamiento se realizó sobre datos en inglés de WebShop.
- Restricciones de licencia: licencia `llama3.2`, sujeta a los términos de la Llama 3.2 Community License; revisar condiciones para uso comercial.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento desde este checkpoint.
- Solo se publican pesos safetensors; no hay cuantizaciones ni pipeline declarado en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de referencia: https://huggingface.co/datasets/osunlp/early-experience
