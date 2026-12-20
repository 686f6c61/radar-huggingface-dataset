# sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT

## Resumen

Llama-3.2-3B-Instruct-UFB-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario sympo-paper como artefacto de referencia del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se ha entrenado sobre la particion `train_prefs` del conjunto HuggingFaceH4/ultrafeedback_binarized, tomando como objetivos las respuestas preferidas, y se distribuye como punto de partida para experimentos de optimizacion de politicas con preferencias ruidosas en el marco del codigo SymPO.

Se trata de un transformer decoder-only de 3.212.749.824 parametros (3,2 mil millones) con la plantilla de chat de Llama 3 y pesos en safetensors y bfloat16, con un tamano de repositorio de 6,4 GB. Su relevancia es metodologica mas que de rendimiento: sirve como linea base reproducible (semilla 0, una epoca, learning rate 5e-6) para comparar metodos de optimizacion con perdidas simetricas frente a enfoques estandar como DPO, y permite reproducir los resultados del articulo.

No es un modelo pensado para produccion generalista, sino un checkpoint de investigacion derivado de un modelo base ya publicado por Meta, por lo que hereda tanto la arquitectura como la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; durante el SFT se uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; hereda los del modelo base Llama 3.2) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y aplica un ajuste fino supervisado sobre las respuestas elegidas de `HuggingFaceH4/ultrafeedback_binarized` (`train_prefs`). La configuracion de entrenamiento documentada es: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512, longitud maxima de prompt 256, precision bfloat16 y semilla 0. El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo.

La innovacion asociada no esta en el modelo en si, sino en el marco experimental: el articulo propone perdidas simetricas para optimizacion de politicas con preferencias ruidosas, y este checkpoint actua como inicializacion o linea base SFT dentro del repositorio nissymori/SymPO. No se documentan en la informacion disponible detalles sobre datos adicionales, RLHF posterior, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat con la plantilla de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas como capacidades heredadas del modelo base (no se documentan evaluaciones especificas en la model card).
- Soporte de tool calling y function calling: no documentado en la model card; depende de lo que soporte el modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base Llama 3.2 declara soporte para varios idiomas, pero este fine-tune no lo detalla.
- Capacidad especial: no dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reproducir la linea base SFT del articulo SymPO con semilla 0 y la configuracion documentada, usando `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT` dentro del repositorio nissymori/SymPO.
- Comparativa de metodos de optimizacion con preferencias: sirve como punto de partida controlado para comparar perdidas simetricas frente a DPO u otras variantes sobre el mismo conjunto UltraFeedback binarizado.
- Estudio de robustez al ruido en etiquetas: al haberse entrenado sobre preferencias binarizadas, es adecuado para analizar como degrada o resiste el modelo cuando se inyecta ruido en las etiquetas de preferencia.
- Ajuste fino posterior en dominios especificos: al ser un modelo de 3,2B con licencia Llama 3.2, puede usarse como base para SFT o DPO en tareas concretas con recursos modestos.
- Evaluacion de tecnicas de alineacion en entornos academicos: util para laboratorios que necesitan un checkpoint pequeno y reproducible para validar hipotesis antes de escalar a modelos mayores.
- Generacion de texto conversacional en prototipos: con transformers y bfloat16 se puede integrar en demos de chat usando la plantilla de Llama 3, aunque no esta optimizado para produccion.
- Analisis de sesgos y comportamiento de modelos SFT: permite comparar respuestas del checkpoint frente al modelo base Instruct para medir el efecto del SFT sobre UltraFeedback.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 8-10 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; con 4 bits, alrededor de 2-2,5 GB (cuantizaciones no publicadas por el autor, pero generables con herramientas estandar).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia por lotes; RTX 4090 o RTX 3090 para inferencia comoda en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16, y en tarjetas de 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; vLLM, llama.cpp u Ollama no estan documentados por el autor pero son compatibles al ser un modelo Llama 3.2 estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2B | no disponible | Llama 3.2 Community | Hugging Face (0 descargas, 0 likes) | SFT sobre UltraFeedback binarizado, checkpoint de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K tokens (segun documentacion de Meta; no verificado en la informacion proporcionada) | Llama 3.2 Community | Hugging Face, ampliamente usado | Modelo base oficial con RLHF de Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32K tokens (segun documentacion de Qwen; no verificado en la informacion proporcionada) | Apache 2.0 (segun documentacion de Qwen) | Hugging Face | Alternativa de licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8K tokens (segun documentacion de Google; no verificado en la informacion proporcionada) | Gemma Terms of Use | Hugging Face | Alternativa de tamano similar |

Nota: los datos de contexto y licencia de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta ficha; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- Entrenado solo 1 epoca con longitud maxima 512 y prompt maximo 256: puede degradar en conversaciones largas o prompts extensos respecto al modelo base.
- Riesgo de alucinacion propio de un modelo de 3,2B, probablemente no reducido por un SFT de una sola epoca sobre UltraFeedback.
- Sesgos: hereda los del modelo base Llama 3.2 y los del conjunto UltraFeedback; no se documenta analisis de sesgos.
- Idiomas: no se documenta lista de idiomas soportados; el entrenamiento con UltraFeedback (mayoritariamente en ingles) puede sesgar el comportamiento hacia el ingles.
- Licencia: Llama 3.2 Community License con restricciones de uso comercial y politica de uso aceptable; es necesario revisar LICENSE.txt y USE_POLICY.md antes de cualquier despliegue.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks; cualquier cifra de rendimiento debe medirse localmente.
- No se documenta soporte explicito de tool calling ni de agentes; no asumirlo en produccion sin validacion.
- El checkpoint esta pensado como linea base SFT en el marco SymPO; su uso fuera de ese contexto experimental no esta avalado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
