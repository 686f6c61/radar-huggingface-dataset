# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4500.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus, orientado a la tarea de compra online del benchmark WebShop. No es un modelo generalista: es un checkpoint experimental de un pipeline de investigación sobre modelos del mundo (world models) e imitación de experto, entrenado en dos etapas secuenciales sobre datos del conjunto Early Experience de WebShop.

El modelo tiene 3.606.752.256 parámetros en pesos safetensors, un tamaño de repositorio de 7,2 GB y una ventana de entrenamiento de 4.096 tokens. La primera etapa (`WM.6215.6215`) entrena con 24.860 filas de transiciones (estado, acción) hacia la siguiente observación real, completando 1,00 época; la segunda (`IL.4500.5248`) entrena con 15.678 filas expertas de `osunlp/early-experience`, pero el checkpoint publicado es una instantánea en el paso 4.500 de una agenda de 5.248, es decir, un 1,15 épocas incompletas.

Su relevancia es limitada y acotada a investigación: sirve como referencia reproducible de un experimento concreto (run `srrwsiwm`, rama `repro/srreal` del repositorio `imagined-experience`), con resultados medidos en WebShop (éxito 44,9 y puntuación 65,1 en 256 episodios). No está pensado para uso general ni para producción fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16; no se documentan cuantizaciones del autor) |
| Idiomas soportados | No disponible (heredados del modelo base, sin evaluación declarada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,6 mil millones de parámetros, y se somete a un ajuste fino completo con LlamaFactory SFT. La configuración declarada es: learning rate 1e-5, agenda coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se organiza en dos etapas. La etapa 1 (`WM.6215.6215`) usa 24.860 filas de modelo del mundo: pares (estado, acción) mapeados a la siguiente observación real, compuestas por transiciones de experto más alternativas propuestas por el propio Llama-3.2-3B-Instruct con sus resultados reales; se completan 6.215 pasos con lote efectivo de 4 filas, equivalentes a 1,00 época. La etapa 2 (`IL.4500.5248`) parte de los pesos de la etapa 1 y entrena con 15.678 filas expertas del conjunto `osunlp/early-experience` (archivo `webshop/expert_sft.jsonl`); el checkpoint publicado corresponde al paso 4.500 de 5.248, es decir, 1,15 épocas sobre ese conjunto, sin completar la agenda. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en el dominio específico de WebShop (selección de acciones de compra a partir de observaciones textuales).
- Modelado de transiciones: predicción de la siguiente observación dado un estado y una acción (etapa de world model).
- Imitación de trayectorias expertas de compra online (etapa de imitation learning).
- Ejecución de episodios multi-paso con hasta 15 pasos por episodio, según la evaluación declarada.
- Capacidades generales heredadas del modelo base Llama-3.2-3B-Instruct (generación, código, multilingüismo), aunque no evaluadas ni documentadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la documentación del autor.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación en modelos del mundo para agentes: el checkpoint permite reproducir y analizar la etapa `WM.6215.6215`, comparando la predicción de transiciones (estado, acción) → siguiente observación con transiciones reales de WebShop. Es adecuado porque se publican los hashes del dataset y el commit exacto en `resume/`.
- Evaluación de imitación de experto en entornos de compra: sirve para medir cuánto se acerca un SFT de 3B a las trayectorias expertas de `osunlp/early-experience` con 15 pasos por episodio y temperatura 0,4, replicando la configuración de la evaluación declarada.
- Línea base para experimentos de planificación con world model: al haber entrenado primero con transiciones y después con filas expertas, es un punto de partida para estudiar si el modelo interno de transiciones mejora la política de compra en episodios de 15 pasos.
- Reproducción de experimentos: el nombre codifica la agenda completa (`WM.6215.6215_IL.4500.5248`) y el repositorio `imagined-experience` documenta las decisiones (D-107, D-108), lo que permite auditar el pipeline de entrenamiento.
- Estudio de checkpoints intermedios: al ser una instantánea en el paso 4.500 de 5.248, permite analizar el efecto de entrenar más o menos épocas sobre las filas expertas en una tarea de agente.
- Prototipado de agentes de compra en entornos simulados: para pruebas internas de políticas de selección de producto y acción con observaciones textuales, siempre que se asuma que el modelo está especializado y no generaliza fuera de WebShop.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop | Success rate | 44,9 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 65,1 | Misma configuración, pesos en el paso 4.500 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No hay comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no documentada por el autor, estimación basada en el tamaño de parámetros).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16 con contexto de 4.096 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura en bf16; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) requiere cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (convirtiendo a GGUF), Ollama (mediante GGUF) y Transformers con safetensors. El autor no documenta ninguna configuración de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4500.5248` | 3,6B | 4.096 (entrenamiento) | Success 44,9 / Score 65,1 | llama3.2 | Hugging Face, 35 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6B | 128K (modelo base) | No disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros SFT de Llama-3.2-3B sobre WebShop | No disponible | No disponible | No disponible | llama3.2 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa más allá del modelo base.

## Limitaciones y advertencias

- Especialización extrema: el ajuste fino está orientado exclusivamente a WebShop; el rendimiento fuera de ese dominio no está evaluado y previsiblemente degrada las capacidades generales del modelo base.
- Checkpoint incompleto: la etapa 2 se detiene en el paso 4.500 de 5.248 (1,15 épocas), por lo que los pesos no corresponden a un entrenamiento finalizado.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos de Llama-3.2-3B-Instruct y de los datos de WebShop.
- Riesgo de alucinación: no evaluado; en tareas de predicción de observaciones, el modelo puede generar transiciones plausibles pero falsas.
- Limitaciones de contexto e idioma: la ventana de entrenamiento es de 4.096 tokens, inferior a la del modelo base; los idiomas soportados no están documentados y los datos de WebShop son en inglés.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones para uso comercial y requiere aceptación de términos; conviene revisar las cláusulas de atribución y uso aceptable antes de cualquier despliegue.
- Caveat para producción: el repositorio no incluye estado del optimizador, no documenta cuantizaciones ni despliegue, y tiene un uso muy bajo (35 descargas, 0 likes); no es un artefacto validado para producción.
- Reproducibilidad: depende de los hashes de dataset y del commit en `resume/` del repositorio `imagined-experience`; cualquier variación en los datos de WebShop puede alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, run `srrwsiwm`, archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Dataset de experto: `osunlp/early-experience` (archivo `webshop/expert_sft.jsonl`)
- Evaluación de referencia: `verl-agent` (validación de WebShop, semillas 1000+)
