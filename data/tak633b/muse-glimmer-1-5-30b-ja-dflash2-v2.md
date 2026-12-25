# tak633b/muse-glimmer-1.5-30b-ja-dflash2-v2

## Resumen

Muse-Glimmer-1.5-30B-JA-DFlash-2-v2 es un modelo borrador (draft model) de decodificacion especulativa de tipo bloque paralelo, especializado en japones y codigo, desarrollado por el usuario tak633b. No es un modelo generativo autonomo: se acopla a un modelo objetivo Muse-Glimmer-1.5-30B (del que deriva el modelo base z-lab/Muse-Glimmer-1.5-30B-DFlash-2) para acelerar la inferencia verificando cada token propuesto, lo que hace la aceleracion matematicamente sin perdida de calidad.

Tecnicamente es una red de 5 capas con arquitectura DFlash-2 (variante de decodificacion especulativa por bloques) exportada en 81 tensores BF16, disenada como reemplazo directo del parametro `--draft-model` en Splash 1.9.1. Esta alineada con el LoRA japones `tak633b/muse-glimmer-1.5-30b-ja-splash-lora` (Glimmer 1.5 v4) y su licencia Apache 2.0 permite uso comercial sin restricciones.

Su relevancia actual es practica: en Apple M5 Max con el modelo objetivo en cuantizacion QAT 4-bit, el borrador eleva la tasa de aceptacion en japones de k1 = 36,1% a 68,8% y el rendimiento en explicaciones tecnicas japonesas de 43,9 a 51,9 tok/s (+18,2%), manteniendo exactamente la misma distribucion de salida que el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (borrador especulativo de bloque paralelo, 5 capas) |
| Parametros totales | 2.772.159.744 (2,77 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (exportado en exactamente 81 tensores BF16; no se ofrece cuantizacion propia) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo sigue el esquema DFlash-2 de decodificacion especulativa: un borrador ligero de 5 capas que propone bloques de tokens en paralelo (block_size = 16 en las mediciones del autor) para que el modelo objetivo los verifique en una sola pasada. Al ser un borrador, el modelo objetivo siempre valida la salida, por lo que la aceleracion es sin perdida respecto a la inferencia estandar. Se exporta en 81 tensores BF16, con un tamanio de repositorio de 5,5 GB, y esta pensado para insertarse directamente en Splash 1.9.1 mediante la bandera `--draft-model`.

El entrenamiento se realizo sobre 216 trayectorias de japones y programacion, segun indica la model card, y el borrador esta alineado con el LoRA `tak633b/muse-glimmer-1.5-30b-ja-splash-lora` (Glimmer 1.5 v4, con 27/30 en `hard_bench_30`). No se detallan en la informacion disponible el numero de tokens totales de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el unico dato indicado es la afinidad con el objetivo y el LoRA mencionado.

## Capacidades

- Aceleracion de generacion de texto en japones y en tareas de codigo mediante decodificacion especulativa (borrador para el objetivo Muse-Glimmer-1.5-30B).
- Propuesta de bloques de tokens en paralelo (block_size de 16) para verificacion sin perdida en Splash 1.9.1.
- Compatibilidad con el LoRA japones `tak633b/muse-glimmer-1.5-30b-ja-splash-lora` (Glimmer 1.5 v4).
- Mejora de la tasa de aceptacion en japones: k1 = 68,8% (frente a 36,1% del DFlash-2 oficial) y est_tau = 2,38 tok/cycle (frente a 1,69).
- Mejora de la tasa de aceptacion en codigo: k1 = 94,4% y est_tau = 10,11 tok/cycle (frente a 8,25).
- Idiomas cubiertos: japones e ingles.
- No soporta vision, audio ni tool calling de forma nativa: es un borrador de decodificacion, no un modelo conversacional independiente.

## Casos de uso

- Aceleracion de asistentes en japones: integrado como `--draft-model` en Splash 1.9.1 junto al objetivo Muse-Glimmer-1.5-30B QAT 4-bit, eleva el rendimiento de 43,9 a 51,9 tok/s en explicaciones tecnicas japonesas (+18,2%) sin degradar la calidad de salida.
- Generacion de documentacion tecnica y empresarial en japones: en redaccion de negocios pasa de 43,5 a 48,1 tok/s (+10,7%), ideal para pipelines de generacion de informes con requisitos de calidad estrictos.
- Copilotos de programacion en japones: en tareas de codigo con mezcla de japones alcanza 111,5 tok/s (+6,5%), y con codigo en ingles 129,0 tok/s (+4,1%), gracias a k1 = 94,4% en aceptacion de tokens de codigo.
- Despliegue local en Apple Silicon: pensado para MLX y Splash 1.9.1 en Apple M5 Max, donde el borrador cabe en memoria junto al objetivo cuantizado y aporta velocidad sin cambiar modelos.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar tasas de aceptacion k1 y est_tau entre un borrador generico y uno afinado a un idioma y dominio concreto.
- Evaluacion de pipelines sin perdida: cualquier caso donde se quiera accelerar un modelo objetivo ya afinado (por ejemplo, con el LoRA v4) sin reentrenar ni cambiar la distribucion de salida, ya que la verificacion posterior garantiza equivalencia.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos en vivo en Apple M5 Max con Splash 1.9.1 y el objetivo `Glimmer 1.5 QAT 4-bit + LoRA v4`:

| Carga de trabajo | DFlash-2 oficial INT4 | ja-dflash2-v2 BF16 (este modelo) | Mejora (sin perdida) |
|---|---:|---:|---:|
| Explicacion tecnica en japones | 43,9 tok/s | 51,9 tok/s | +18,2% (+8,0 tok/s) |
| Redaccion de negocios en japones | 43,5 tok/s | 48,1 tok/s | +10,7% (+4,6 tok/s) |
| Japones + codigo Python | 104,7 tok/s | 111,5 tok/s | +6,5% (+6,8 tok/s) |
| Codigo Python en ingles | 124,0 tok/s | 129,0 tok/s | +4,1% (+5,0 tok/s) |

| Metrica offline (val, block_size=16) | DFlash-2 oficial | Este modelo |
|---|---:|---:|
| Aceptacion k1 en japones | 36,1% | 68,8% |
| est_tau en japones (tok/cycle) | 1,69 | 2,38 |
| Aceptacion k1 en codigo | no disponible | 94,4% |
| est_tau en codigo (tok/cycle) | 8,25 | 10,11 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es un generador autonomo sino un borrador de decodificacion especulativa.

## Requisitos de hardware

- Repositorio de 5,5 GB, pero los pesos reales son 2,77 mil millones de parametros en BF16 (aproximadamente 5,5 GB de VRAM/unified memory solo para el borrador).
- Pensado para Apple Silicon con MLX y Splash 1.9.1; las mediciones del autor se realizaron en Apple M5 Max.
- Debe convivir en memoria con el modelo objetivo Muse-Glimmer-1.5-30B, preferiblemente en cuantizacion QAT 4-bit (segun la configuracion de ejemplo de la model card).
- No se reporta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion disponible; el motor previsto es Splash 1.9.1.
- Throughput observado con el objetivo QAT 4-bit y LoRA v4 en M5 Max: entre 48,1 y 129,0 tok/s segun carga de trabajo.
- Latencia no disponible de forma independiente; la ganancia se expresa en tok/s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---:|---|---|
| Muse-Glimmer-1.5-30B-JA-DFlash-2-v2 (este) | Borrador DFlash-2 | 2,77B (BF16) | no disponible | k1 ja 68,8%; est_tau codigo 10,11 | Apache-2.0 |
| Official DFlash-2 (INT4) | Borrador DFlash-2 | no disponible | no disponible | k1 ja 36,1%; est_tau ja 1,69 | no disponible |
| z-lab/Muse-Glimmer-1.5-30B-DFlash-2 | Borrador DFlash-2 | no disponible | no disponible | no disponible | no disponible |
| tak633b/muse-glimmer-1.5-30b-ja-splash-lora | LoRA sobre objetivo | no disponible | no disponible | 27/30 en hard_bench_30 | no disponible |

No se dispone de datos de benchmark comparables de otros borradores especulativos en la informacion suministrada, por lo que la comparativa se limita al DFlash-2 oficial y a los componentes del mismo ecosistema.

## Limitaciones y advertencias

- Es un borrador de decodificacion especulativa: no puede usarse como modelo de generacion autonomo ni como chat directo.
- Solo cubre japones e ingles; el rendimiento en otros idiomas no se ha medido y podria reducir la tasa de aceptacion.
- Las aceleraciones reportadas son especificas de Splash 1.9.1, Apple M5 Max y del objetivo QAT 4-bit con LoRA v4; extrapolar a otras GPUs o motores no esta garantizado.
- No se documentan datos de sesgo, alucinacion ni longitud de contexto del propio borrador (la calidad final depende del modelo objetivo, no del borrador).
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base y el objetivo deben revisarse por separado antes de desplegar en produccion.
- Requiere el ecosistema MLX/Splash; no se reportan conversores a GGUF ni integraciones alternativas.
- Es un modelo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria independiente de los datos reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/muse-glimmer-1.5-30b-ja-dflash2-v2
- Modelo base: https://huggingface.co/z-lab/Muse-Glimmer-1.5-30B-DFlash-2
- LoRA japones relacionado: https://huggingface.co/tak633b/muse-glimmer-1.5-30b-ja-splash-lora
- Objetivo de ejemplo en la model card: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (ruta citada en el ejemplo de uso, no verificada)
