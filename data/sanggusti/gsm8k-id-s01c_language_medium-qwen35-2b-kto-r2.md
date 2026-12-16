# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` en el marco de un estudio de *native-preference-tuning* centrado en lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en indonesio sobre el conjunto GSM8K traducido, sin degradar el rendimiento en ingles.

El ajuste se realizo con LoRA (r=16, alpha=32, todos los modulos lineales) sobre 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs`, con 3 epocas, learning rate 5e-6 y longitud maxima de 3072 tokens. El checkpoint reporta una mejora de +1,97 puntos de exactitud en indonesio (0,6816 frente a 0,6619 del base) y +1,36 en ingles (0,8044 frente a 0,7908), con intervalos de confianza Wilson al 95 % sobre 1319 ejemplos.

Es relevante como artefacto de investigacion reproducible: documenta hiperparametros, revisiones de dataset y evaluaciones con intervalos, algo poco habitual en checkpoints de ajuste fino pequenos. No obstante, es un modelo de investigacion con 53 descargas y sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA fusionado o aplicado sobre el base |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; tamano del repo 3,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; `max_length` de entrenamiento 3072 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | indonesio (`id`) como idioma objetivo; evaluado tambien en ingles (`en`) |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). Sobre el se aplica un ajuste fino con LoRA de rango 16 y alpha 32 en todos los modulos lineales, incluyendo las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones internas `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que sugiere que el base incorpora componentes de atencion lineal o hibridos con estado recurrente.

El entrenamiento usa KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares emparejados, con `beta` 0,1, batch efectivo de 4 (batch 2 por dispositivo con acumulacion de 2), 3 epocas, scheduler coseno con warmup del 3 %, `max_grad_norm` 1,0, `weight_decay` 0 y `lora_dropout` 0,05. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953...`), con 388 filas y cobertura 0,388, generadas mediante rejection fine-tuning (RFT) sobre GSM8K en indonesio. La semilla es 22 y la configuracion de serie es `s01c_language_medium`.

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos, orientado a problemas de tipo GSM8K.
- Resolucion de problemas matematicos en indonesio, con evaluacion especifica en ese idioma.
- Mantenimiento del rendimiento en ingles tras el ajuste (evaluacion de regresion en `gsm8k-en`).
- Capacidades heredadas del base Qwen3.5-2B (generacion, codigo, multilingue) no documentadas en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo se evalua con `max_tokens` 2048 y temperatura 0,0.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de metodos de preferencia en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, hiperparametros fijados) para estudiar si KTO mejora el razonamiento aritmetico en indonesio frente a SFT o DPO.
- Investigacion sobre regresion multilingue: permite medir el intercambio entre mejora en indonesio (+1,97 puntos) y comportamiento en ingles (+1,36 puntos) usando el scorer `numeric_match_locale` con intervalos Wilson.
- Generacion de respuestas de referencia para destilacion: al estar ajustado sobre pares RFT de GSM8K-id, puede usarse para producir soluciones candidatas en pipelines de anotacion o filtrado.
- Prototipado de tutoria matematica en indonesio: con 2B parametros y ventana de 3072 tokens puede desplegarse en entornos con recursos limitados para responder problemas aritmeticos escolares.
- Banco de pruebas de infraestructura de inferencia: su tamano (repo de 3,9 GB en safetensors) lo hace adecuado para validar pipelines de transformers, cuantizacion y servidores de inferencia antes de escalar a modelos mayores.
- Estudio de calibracion de decodificacion: la evaluacion a temperatura 0,0 con 2048 tokens maximos sirve de base para analizar sensibilidad al muestreo en tareas de coincidencia numerica.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048, intervalos Wilson al 95 %, n=1319 por condicion. Delta expresado en puntos de exactitud respecto al base fijado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint KTO nativo | 0,6816 [0,656; 0,706] | 1319 | 0,6619 | +1,97 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del repo no esta confirmado y el tamano del repo es de 3,9 GB, lo que sugiere pesos en precision de 16 bits o similar para un modelo de ~2B, pero no debe inferirse VRAM a partir de ese dato.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por el nombre del base (`Qwen3.5-2B`) cabria esperar viabilidad en GPU de consumo con cuantizacion, pero no hay datos que lo respalden.
- Opciones de despliegue: la model card declara `library_name: transformers`, por lo que la ruta soportada es la libreria `transformers`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | no disponible (base 2B) | no disponible (entrenamiento 3072) | 0,6816 (n=1319) | MIT | Hugging Face, 53 descargas |
| `Qwen/Qwen3.5-2B` (base) | ~2B (segun nombre) | no disponible | 0,6619 (n=1319) | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no hay validacion independiente.
- Sesgos conocidos: no documentados, pero el ajuste se limita a 388 filas de GSM8K-id, por lo que el dominio cubierto es estrecho (problemas aritmeticos escolares).
- Riesgo de alucinacion: no evaluado; la evaluacion se basa en coincidencia numerica exacta, que no penaliza razonamientos incorrectos que acierten el numero final.
- Limitaciones de contexto e idioma: el entrenamiento usa `max_length` 3072; no se documenta la ventana nativa del base ni el comportamiento fuera de indonesio e ingles.
- Restricciones de licencia: la model card declara MIT, pero la ficha de Hugging Face no expone licencia; conviene verificar antes de uso comercial, junto con la licencia del modelo base Qwen3.5-2B, no disponible aqui.
- Caveat de produccion: el checkpoint es un adaptador LoRA entrenado con `train_on_inputs: True`; debe confirmarse si los pesos del repo son el adaptador o el modelo fusionado antes de desplegar.
- Reproducibilidad: se documentan semilla, revisiones de dataset y hiperparametros, pero no se publican los logs completos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
