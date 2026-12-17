# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.0

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.0 es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper, asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un SFT previo sobre datos Alpaca (sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y se entrena con el metodo SymPO empleando una funcion de perdida sigmoide, sin ruido de etiquetas en las preferencias.

Su relevancia es fundamentalmente metodologica: sirve como referencia experimental para evaluar optimizacion de politicas con perdidas simetricas en escenarios de preferencias ruidosas. Es un transformer denso de 3.212.749.824 parametros, con contexto de 128.000 tokens heredado de la familia Llama 3.2, y se distribuye en formato safetensors bajo la licencia Llama 3.2 Community License.

Al tratarse de un modelo de investigacion con 0 descargas y 0 likes en el Hub, su interes practico es limitado fuera de la reproduccion de resultados del paper; no obstante, puede utilizarse como punto de comparacion frente a variantes con ruido inyectado del mismo estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2; el entrenamiento uso max length 512 / max prompt length 256) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (la model card no lista idiomas; Llama 3.2 declara soporte oficial para 8 idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.2 con 3.212.749.824 parametros, inicializado desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT, que a su vez deriva de meta-llama/Llama-3.2-3B-Instruct. El ajuste se realiza con SymPO y perdida sigmoide, con beta = 0,1 y recorte (clipping) de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-10, 10].

Los datos de preferencia provienen del conjunto Alpaca comparison data de GPT-4-LLM (comparison_data_v2.json): respuestas de tres modelos a cada instruccion Alpaca, puntuadas por GPT-4, donde la respuesta mejor y la peor forman el par de preferencia y los empates se descartan. Se reservan 2.000 prompts como split de test. El entrenamiento usa 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0. En esta variante concreta no se inyecta ruido de etiquetas (noise0.0), lo que la convierte en la condicion de control del estudio.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de chat de Llama 3 conservada en el tokenizer.
- Razonamiento y respuesta a instrucciones generales heredados de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base).
- Soporte multilingue segun las capacidades declaradas por Llama 3.2 (8 idiomas oficiales), aunque la model card no lo detalla.
- No se declara soporte de tool calling, function calling, agentes ni modo thinking en la informacion proporcionada.
- No se declara soporte de vision ni audio en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint corresponde a la condicion sin ruido (noise0.0) del estudio SymPO y sirve como linea base para comparar frente a variantes con ruido de etiquetas inyectado, usando el codigo de nissymori/SymPO.
- Evaluacion de perdidas simetricas en RLHF: permite medir el efecto del recorte de recompensa [-10, 10] y de la perdida sigmoide frente a DPO u otras alternativas sobre el conjunto de test de 2.000 prompts Alpaca.
- Generacion de respuestas conversacionales en prototipos: al ser un fine-tune de Llama-3.2-3B-Instruct con plantilla de chat, puede usarse para generar respuestas a instrucciones en entornos de prueba con recursos limitados.
- Analisis de robustez frente a preferencias ruidosas: combinado con las variantes noise>0 del mismo autor, permite estudiar como degrada el rendimiento al aumentar la tasa de ruido en las etiquetas de preferencia.
- Fine-tuning posterior como punto de partida: al estar inicializado desde un SFT Alpaca, puede servir de base para experimentos adicionales de alineamiento en un modelo de 3B con contexto de 128.000 tokens.
- Docencia y formacion: ejemplo reproducible de pipeline completo (SFT + optimizacion de preferencias con perdida simetrica) con hiperparametros y datos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB de pesos (tamano del repo), por lo que se necesita del orden de 7-8 GB de VRAM contando cache KV y overhead.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de VRAM; en 4 bits, aproximadamente 2-2,5 GB (estimaciones basadas en el numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090) para inferencia en bfloat16 o cuantizado; A100/H100 para entrenamiento o inferencia con lotes grandes.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag text-generation-inference y endpoints_compatible), y en general herramientas compatibles con safetensors como vLLM; llama.cpp/Ollama requeririan conversion a GGUF no publicada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.0 | 3.212.749.824 | 128.000 | SymPO, perdida sigmoide, sin ruido | llama3.2 | Hub, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 | Instruct original de Meta | llama3.2 | Hub, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.212.749.824 | 128.000 | SFT sobre Alpaca (modelo inicial) | llama3.2 | Hub |
| Otras variantes SymPO del mismo autor (noise>0) | 3.212.749.824 | 128.000 | SymPO con ruido de etiquetas | llama3.2 | Hub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, metodo y licencia.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Riesgo de alucinacion y sesgos heredados de Llama-3.2-3B-Instruct y de los datos Alpaca/GPT-4-LLM, no evaluados en la model card.
- Longitud de contexto: aunque la arquitectura soporta 128.000 tokens, el entrenamiento uso max length 512 y max prompt length 256, por lo que el rendimiento mas alla de esas longitudes no esta garantizado.
- Idiomas: la model card no declara idiomas soportados; el soporte multilingue depende de lo heredado de Llama 3.2.
- Licencia: Llama 3.2 Community License con la Acceptable Use Policy de Llama 3.2; el uso comercial esta sujeto a esas condiciones (incluida la clausula de atribucion "Built with Llama").
- Al ser un fine-tune sobre datos de preferencia Alpaca, puede presentar sobreajuste al estilo y dominio de ese conjunto.
- No se proporcionan pesos cuantizados ni versiones GGUF; la cuantizacion requeriria conversion manual.
- No se declara soporte de tool calling, agentes ni vision; no debe asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.0
- Modelo base SFT: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo original: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
