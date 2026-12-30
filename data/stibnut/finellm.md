# Stibnut/FineLLM

## Resumen

FineLLM es un modelo de lenguaje de 1.212 mil millones de parametros con arquitectura tipo GPT-2, publicado por el usuario Stibnut en Hugging Face bajo licencia Apache 2.0. Segun la model card, fue preentrenado sobre 40.000 millones de tokens de FineWeb-Edu y cuenta con una variante instructiva obtenida mediante fine-tuning supervisado completo (SFT) sobre el dataset smol-smoltalk.

El modelo fue construido originalmente en PyTorch y se distribuye en formato safetensors con un tamano de repositorio de 9,7 GB. Su ventana de contexto es de 1024 tokens, con un tokenizador GPT-2 de 50.257 entradas, 40 capas, 24 cabezas de atencion y una dimension de modelo (d_model) de 1536.

Se trata de un proyecto personal de aprendizaje a escala, segun declara el propio autor, cuyo objetivo era comprender el funcionamiento interno de los LLM. No dispone de benchmarks publicados ni de documentacion tecnica detallada mas alla de la model card, por lo que su relevancia practica para produccion es limitada y debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parametros totales | 1.212 mil millones (1.212B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tokenizador GPT-2, entrenado principalmente en ingles via FineWeb-Edu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Dimensiones adicionales declaradas por el autor: d_model de 1536, 40 capas, 24 cabezas de atencion y tokenizador GPT-2 con vocabulario de 50.257 tokens.

## Arquitectura y entrenamiento

FineLLM es un transformer decoder-only de estilo GPT-2 con 1.212 mil millones de parametros, 40 capas, 24 cabezas de atencion y dimension de modelo de 1536. Emplea el tokenizador clasico de GPT-2 con 50.257 tokens y una ventana de contexto fija de 1024 tokens.

El preentrenamiento se realizo sobre 40.000 millones de tokens del corpus FineWeb-Edu. La variante instructiva se obtuvo mediante SFT completo sobre smol-smoltalk. La model card no detalla la composicion exacta del dataset, el regimen de entrenamiento (learning rate, batch size, hardware) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El autor indica que el modelo se construyo originalmente en PyTorch y se importo a Hugging Face en safetensors, y reconoce que la mayor parte del codigo del proyecto fue generada con asistencia de modelos (Gemini y Astra).

## Capacidades

- Generacion de texto autoregresiva en el estilo de un LLM decoder-only de tamano pequeno.
- Variante instructiva (FineLLM-instruct) ajustada por SFT para seguir instrucciones conversacionales basicas.
- Capacidad multilingue: no disponible; el entrenamiento se basa en FineWeb-Edu, predominantemente en ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Prototipado educativo y aprendizaje: el modelo permite estudiar el ciclo completo de preentrenamiento y SFT en un tamano manejable (1.2B parametros), util como referencia didactica para quienes quieren entender el pipeline.
- Experimentos academicos de bajo coste: por su tamano, se puede fine-tunear en una sola GPU consumer para estudiar tecnicas de SFT, LoRA o cuantizacion sobre un transformer estandar.
- Generacion de texto corto en ingles: tareas de continuacion o resumen de fragmentos de hasta 1024 tokens, siempre con revision humana por la ausencia de benchmarks.
- Base para ablations sobre datos de entrenamiento: al estar entrenado sobre FineWeb-Edu, permite comparar el efecto del dataset frente a otros modelos del mismo orden de parametros.
- Evaluacion de tecnicas de decodificacion: su arquitectura GPT-2 estandar lo hace adecuado para probar estrategias de muestreo, beams o decodificacion especulativa en entornos de investigacion.
- Demo local con llama.cpp u Ollama: puede servir para validar pipelines de despliegue en entornos sin GPU dedicada una vez convertido a GGUF, aunque no hay cuantizaciones oficiales publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks y mas informacion se publicaran "en breve".

## Requisitos de hardware

- VRAM estimada para inferencia: en precision FP16/bf16, aproximadamente 2,4-2,6 GB solo de pesos; con overhead de activaciones y KV cache (contexto 1024) se recomienda al menos 4 GB. En cuantizacion int8 rondaria 1,3-1,5 GB; en int4, unos 0,8-1,0 GB (estimaciones basadas en el numero de parametros, no en datos oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, T4); A100/H100 no son necesarias y serian sobredimensionadas.
- Cabe en GPU consumer: si, con holgura en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: al ser un transformer GPT-2 estandar en safetensors, es compatible con frameworks como Hugging Face Transformers; para cuantizacion y CPU, cabria conversion a GGUF para llama.cpp u Ollama (no hay conversiones oficiales publicadas). vLLM y TGI son compatibles en teoria con arquitecturas GPT-2, pero no hay configuracion verificada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de entrenamiento | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| FineLLM (Stibnut) | 1.212B | 1024 | 40B tokens FineWeb-Edu | Apache 2.0 | No |
| SmolLM2-1.7B | 1,7B | 8192 | No disponible en esta ficha | Apache 2.0 | Si |
| Qwen2.5-1.5B | 1,5B | 32768 | No disponible en esta ficha | Apache 2.0 (mayoria variantes) | Si |
| TinyLlama-1.1B | 1,1B | 2048 | 3T tokens (declarado por sus autores) | Apache 2.0 | Si |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas fichas antes de citarlos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Proyecto personal de aprendizaje: el autor reconoce que es un ejercicio de escala educativa y que su codigo fue en gran parte generado por otros modelos; no hay garantia de calidad de entrenamiento ni de reproducibilidad.
- Ventana de contexto muy corta (1024 tokens), inferior a la de modelos comparables contemporaneos.
- Entrenamiento centrado en FineWeb-Edu, un corpus educativo en ingles: es esperable un rendimiento pobre en castellano y otros idiomas.
- Riesgo de alucinacion alto y sin mitigaciones documentadas (no se mencionan RLHF, DPO ni guardrails).
- Sin informacion sobre sesgos, filtrado de datos o evaluacion de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y soporte hace desaconsejable su uso en produccion sin validacion exhaustiva.
- No hay cuantizaciones oficiales ni configuraciones listas para vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Stibnut/FineLLM
- No se encontraron otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
