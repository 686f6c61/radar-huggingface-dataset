# VOIDASI/voidasi-gpt

## Resumen

VOIDASI/voidasi-gpt es un checkpoint de un modelo de lenguaje de tipo GPT entrenado desde cero por VOIDASI mediante su propio pipeline de entrenamiento. Con aproximadamente 0,9 millones de parametros, se trata de un artefacto de prueba de humo (smoke checkpoint) disenado para validar el flujo completo de entrenamiento, tokenizacion, guardado de checkpoints y servido local, no para uso en produccion.

El modelo emplea una arquitectura PyTorch personalizada, no compatible con la libreria Transformers ni con TGI, y se sirve mediante un script incluido (`serve.py`) que expone una API local compatible con OpenAI. Su relevancia es limitada: no es un modelo de frontera ni compite con modelos open-weight establecidos; su interes radica en servir como referencia minima verificable del pipeline de VOIDASI, cuyo camino de produccion segun la model card es la variante Astra QLoRA sobre una base open-weight.

No se dispone de datos publicados sobre idiomas soportados, longitud de contexto, volumen de datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT personalizada en PyTorch (no Transformers) |
| Parametros totales | ~0,9 M (0,9 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`) |

## Arquitectura y entrenamiento

La model card indica que se trata de una arquitectura GPT personalizada implementada en PyTorch (`model.py` y `config.json`), entrenada desde cero con el pipeline propio del repositorio. No se especifican el numero de capas, dimensiones de embedding, mecanismo de atencion, funcion de activacion ni otros hiperparametros de arquitectura.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El unico dato cuantitativo disponible es el tamano aproximado de 0,9 millones de parametros, lo que situa al modelo en la categoria de juguete o smoke test, muy por debajo de cualquier modelo de lenguaje utilizable en tareas reales.

## Capacidades

- Generacion de texto basica, segun el pipeline declarado (`text-generation`).
- Servido local mediante API compatible con OpenAI a traves de `serve.py`.
- Validacion del pipeline de tokenizacion, checkpoint y despliegue de VOIDASI.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingueismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Pruebas de humo del pipeline de entrenamiento: el checkpoint permite verificar que el flujo de entrenamiento, guardado y carga de pesos funciona de extremo a extremo antes de escalar a modelos mayores.
- Validacion de la API local: `serve.py` expone un endpoint compatible con OpenAI que puede usarse para comprobar la integracion de clientes y herramientas antes de conectar un modelo real.
- Test de tokenizador: permite comprobar el comportamiento de `tokenizer.py` y `tokenizer.json` en un entorno controlado y reproducible.
- Integracion continua del repositorio VOIDASI: sirve como artefacto de regresion para detectar roturas en el codigo de arquitectura o de servido.
- Docencia y aprendizaje: por su tamano minimo, es util para ilustrar el ciclo completo de un modelo GPT desde cero sin requerir hardware especializado.
- Verificacion de checksums y reproducibilidad: el archivo `pytorch_model.pt.sha256` permite validar la integridad del artefacto en pipelines de distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 0,9 M de parametros el checkpoint cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; el propio autor lo describe como un checkpoint de CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: `serve.py` incluido en el repositorio o el servidor `voidai-gpt`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no usa el formato Transformers.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 0,9 M de parametros se espera una latencia muy baja en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VOIDASI/voidasi-gpt | ~0,9 M | no disponible | GPL-3.0 | PyTorch | Smoke checkpoint, no produccion |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Transformers / safetensors | Modelo de referencia minimo, ampliamente soportado |
| TinyStories (Microsoft) | 1-33 M | 512-2048 | MIT | Transformers | Entrenado para texto coherente en dominios simples |
| SmolLM-135M | 135 M | 2048 | Apache-2.0 | Transformers / GGUF | Modelo pequeno utilizable en produccion |

La comparativa muestra que voidasi-gpt es ordenes de magnitud menor que cualquier alternativa practica y carece de soporte en ecosistemas estandar. No se dispone de datos de rendimiento para comparar en tareas concretas.

## Limitaciones y advertencias

- El propio autor lo declara explicitamente: no es un modelo de produccion, sino un checkpoint de prueba de humo de 0,9 M de parametros.
- Riesgo elevado de alucinacion y de generar texto incoherente; la model card recomienda verificar cualquier salida factual.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del dataset.
- No se documentan idiomas soportados ni longitud de contexto.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser restrictivas para integracion en productos propietarios; conviene revisar la compatibilidad antes de un uso comercial.
- No es compatible con Transformers, TGI, vLLM, llama.cpp ni Ollama; el despliegue requiere usar el codigo incluido en el repositorio.
- El modelo no reclama consciencia ni calidad de produccion, segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt
