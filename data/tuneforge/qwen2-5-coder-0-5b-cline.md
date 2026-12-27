# tuneforge/qwen2.5-coder-0.5b-cline

## Resumen

`tuneforge/qwen2.5-coder-0.5b-cline` es un adaptador LoRA publicado por TuneForge sobre el modelo base `Qwen/Qwen2.5-Coder-0.5B`, especializado en autocompletado de codigo TypeScript y en tareas de fill-in-the-middle (FIM) dentro de un editor. El ajuste fino se realizo sobre el codigo fuente del repositorio `cline/cline` en el commit `9989d14323`, por lo que el adaptador conoce parcialmente la estructura, los patrones y la API interna de ese proyecto concreto.

El modelo no es conversacional: esta pensado para completar huecos en archivos abiertos, no para mantener un dialogo. Su relevancia practica radica en que demuestra un flujo de personalizacion muy ligero: un adaptador de rango 16 entrenado en CPU, en una sola pasada de 225 pasos y con 1,800 ejemplos, que se distribuye en formato GGUF para cargarse con `llama-server` y ser consumido por plugins como `llama.vscode` o `llama.vim`.

El autor reporta una mejora modesta pero medible en un test mantenido: 77.4% de tokens exactos frente al 75.5% del modelo base, es decir, alrededor de un 7% menos de errores sobre 2,192 tokens de 96 fragmentos extraidos de 29 archivos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA de rango 16 sobre todas las capas lineales |
| Parametros totales | No disponible en la ficha; el modelo base es Qwen2.5-Coder-0.5B (500 millones de parametros segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye como pesos PEFT (safetensors) y como `adapter.gguf`; el ejemplo oficial usa el base en Q8_0 |
| Idiomas soportados | No disponible (la tarea es codigo TypeScript) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (`adapter.gguf`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-0.5B, un modelo decoder-only de 0.5B parametros. El ajuste es un LoRA de rango 16 aplicado a todas las capas lineales, con tasa de aprendizaje 0.0002 y una sola pasada sobre los datos. El entrenamiento consistio en 225 pasos de hasta 8 ejemplos cada uno, con un maximo de 768 tokens por ejemplo, ejecutado en CPU y en media precision.

El conjunto de entrenamiento consta de 1,800 ejemplos extraidos del repositorio `cline/cline` en el commit `9989d14323`: huecos a rellenar (FIM) y cuerpos de funciones documentadas. La model card indica que los ejemplos proceden de como maximo 300 archivos. La evaluacion se realizo con un conjunto reservado de 96 fragmentos de codigo de 29 archivos, 2,192 tokens en total; se excluyeron archivos que son copias de codigo de entrenamiento y se proporciono el primer token de cada respuesta. El test cuenta tokens coincidentes, no ejecuta el codigo.

## Capacidades

- Autocompletado de codigo TypeScript en editor, orientado a fill-in-the-middle mediante los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generacion de cuerpos de funciones a partir de documentacion, segun el tipo de ejemplos usados en el entrenamiento.
- Inferencia en local con llama.cpp mediante `llama-server` y carga del adaptador en formato GGUF.
- Integracion directa con plugins de editor que detectan el servidor en el puerto 8012 (`llama.vscode`, `llama.vim`).
- Uso en Python mediante `peft` y `transformers` con `PeftModel.from_pretrained`.
- No soporta conversacion ni chat: la model card lo indica explicitamente.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en editor para proyectos TypeScript con convenciones proximas a cline/cline: el modelo rellena huecos entre codigo existente usando la sintaxis FIM, y su tamano de 0.5B permite ejecutarlo en un portatil junto al editor.
- Asistencia offline en estaciones de desarrollo sin acceso a la nube: el adaptador se carga con `llama-server` sobre un base Q8_0 y da servicio a `llama.vscode` o `llama.vim` sin salida a internet.
- Prototipado de flujos de personalizacion sobre repositorios propios: sirve como referencia reproducible (LoRA rango 16, 1,800 ejemplos, entrenamiento en CPU) para evaluar si el ajuste aporta mejoras medibles antes de invertir en modelos mayores.
- Generacion de cuerpos de funciones documentadas: el entrenamiento incluye cuerpos de funciones con documentacion, por lo que resulta adecuado para completar stubs a partir de comentarios y firmas.
- Evaluacion comparativa de adaptadores: su metodologia de test (96 fragmentos, 29 archivos, 2,192 tokens, `score.json` por archivo) permite replicar el protocolo para medir adaptadores alternativos.
- Demostraciones y entornos educativos sobre fine-tuning ligero: el coste computacional es minimo (225 pasos en CPU, media precision) y el resultado se distribuye en formatos faciles de cargar.

## Benchmarks y rendimiento

Unica metrica publicada en la model card: porcentaje de tokens exactos en el conjunto de prueba FIM.

| Modelo | Tokens exactos (92 fragmentos, 2,192 tokens) |
|---|---|
| Qwen2.5-Coder-0.5B (base) | 75.5% |
| `tuneforge/qwen2.5-coder-0.5b-cline` | 77.4% |

El autor indica que el adaptador comete aproximadamente un 7% menos de errores. El test cuenta tokens coincidentes y no ejecuta el codigo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. La model card indica que el modelo esta pensado para ejecutarse en un portatil y que el entrenamiento se realizo en CPU.
- GPU recomendadas: no se especifican. Dado el tamano de 0.5B parametros del base, el ejemplo oficial plantea despliegue local sin indicar GPU concreta.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el autor afirma que es un modelo pequeno que funciona en portatil.
- Opciones de despliegue: `llama-server` con `-hf ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF --lora adapter.gguf --port 8012`; en Python mediante `peft` + `transformers` + `torch`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tuneforge/qwen2.5-coder-0.5b-cline` | 0.5B base + LoRA rango 16 | No disponible | 77.4% tokens exactos (test propio) | Apache-2.0 | PEFT y GGUF en Hugging Face |
| Qwen2.5-Coder-0.5B (base) | 0.5B | No disponible | 75.5% tokens exactos (mismo test) | Apache-2.0 | Hugging Face, GGUF en ggml-org |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador conoce el repositorio cline/cline solo en el commit `9989d14323` y solo parcialmente: los ejemplos proceden de como maximo 300 archivos.
- No es un modelo conversacional; no debe usarse como asistente de chat.
- El test de evaluacion cuenta tokens y no ejecuta el codigo; no valida correctitud funcional ni seguridad.
- Con 0.5B parametros, la calidad del codigo generado es limitada: el autor recomienda revisar las sugerencias antes de aceptarlas.
- La versao GGUF usa un base cuantizado en Q8_0, que puede generar salidas ligeramente distintas respecto a la version Python.
- Riesgo de alucinacion de APIs y simbolos internos del repositorio: el modelo puede inventar nombres o firmas plausibles dentro del estilo de cline/cline.
- Sesgos conocidos: no disponible.
- Idiomas: no disponible; el entrenamiento se centra en codigo TypeScript del repositorio indicado.
- Licencia: el adaptador es Apache-2.0. El codigo de entrenamiento tambien es Apache-2.0 (Copyright 2026 Cline Bot Inc.), con copia en `SOURCE_LICENSE`. El modelo no esta fabricado ni respaldado por Cline Bot Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-cline
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Repositorio cline/cline: https://github.com/cline/cline
- Commit de entrenamiento: https://github.com/cline/cline/tree/9989d14323e87ca176c90916100e9437751b9129
- Adaptador GGUF: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-cline/resolve/main/adapter.gguf
- Base GGUF Q8_0: https://huggingface.co/ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF
- Plataforma del autor: https://tuneforge.me
