# wspbase/minatar-seaquest-policy-fix

## Resumen

MinAtar Seaquest Policy Fix es un parche de pesos (weight-space patch) publicado por wspbase como espejo del trabajo original de Ahmed Dawod (wsplab-patch-minatar-seaquest). No es un modelo de lenguaje: es un conjunto de 32 entradas `float32` que modifican los pesos de una red MLP de tres capas entrenada para jugar Seaquest en el entorno MinAtar. El parche se aplica sobre un checkpoint base escrito a mano y se distribuye en formato `.safetensors` de 2,3 KB.

El problema que resuelve es concreto y acotado: mejorar la politica de un agente de refuerzo en un entorno de investigacion sin reentrenamiento ni gradientes. Los 32 valores editados (16 en `W2`, 14 en `b2`, 1 en `W3` y 1 en `b3`, dejando `W1` y `b1` intactos) elevan el retorno medio de 52,13 a 75,74 en 2.000 episodios retenidos, con una diferencia pareada de +23,61 ± 1,21.

Su relevancia es metodologica, no de producto: sirve como evidencia reproducible de que la programacion en espacio de pesos (weight-space programming) puede producir mejoras medibles en politicas de RL, y como ejemplo de conversion byte-exacta entre formatos (`edit.npz` de 1.477 bytes a `patch.safetensors` de 2.368 bytes). El repo tiene 0 descargas y 0 likes, y el tamano total es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas (W1, b1, W2, b2, W3, b3) para politica RL en MinAtar Seaquest |
| Parametros totales | no disponible (el parche modifica 32 entradas `float32`; el recuento total del MLP base no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `float32`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.safetensors` (parche de 2.368 bytes); original en `.npz` (1.477 bytes) |

## Arquitectura y entrenamiento

El modelo base es una red MLP de tres capas con sesgos (`W1`, `b1`, `W2`, `b2`, `W3`, `b3`) escrita a mano por GPT-6 Astra en el Experimento 5 de *Sparks of Weight-Space Programming* (Takehi, Teoh, Zhang & Khattab), publicada bajo CC BY 4.0 con hash SHA-256 `2d1176219f6091786412de40b42ff6c7670aebffa8b935ccc4841be6071db2e7`. La tarea es Seaquest en MinAtar, una version simplificada de Atari con observaciones en rejilla reducida.

El parche no implica entrenamiento ni calculo de gradientes: son 32 ediciones directas de valores `float32` sobre los pesos del checkpoint base. La evaluacion original reporta 2.000 episodios retenidos con retorno medio de 52,13 en el original frente a 75,74 en el editado, con 1.260 episodios mejores y 606 peores. El control de edicion aleatoria del mismo tamano obtiene 0,92, lo que respalda que la mejora no es artefacto del ruido. La conversion de `edit.npz` a `patch.safetensors` y su aplicacion sobre el base producen 0 diferencias de bit y hashes SHA-256 identicos en las 6 tensores, segun `byte_exact_report.json`.

## Capacidades

- Generacion de acciones para el entorno MinAtar Seaquest a partir de observaciones en rejilla.
- Mejora de politica sin reentrenamiento: aplicacion de un delta de pesos sobre un MLP existente.
- Conversion byte-exacta entre `.npz` y `.safetensors` verificada por hash en los 6 tensores.
- Aplicacion mediante la libreria `wspflow` sobre un modelo base fijado por hash.
- Reproducibilidad de la evaluacion: informe con registros de sesion y metodologia en el repo original.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues: el alcance es exclusivamente el entorno MinAtar Seaquest.

## Casos de uso

- Investigacion en weight-space programming: usar el parche como caso de referencia con evaluacion pareada y control aleatorio para validar tecnicas de edicion directa de pesos en RL.
- Reproduccion de experimentos: aplicar `patch.safetensors` sobre el `base/model.safetensors` fijado por SHA-256 para replicar el retorno de 75,74 sin reentrenar.
- Benchmark de herramientas de parcheo: comparar `wspflow` con otros pipelines de aplicacion de deltas de pesos usando la verificacion byte-exacta como criterio.
- Docencia en RL: ilustrar como 32 valores `float32` en las capas `W2`, `b2`, `W3` y `b3` alteran el comportamiento de una politica en un entorno de juguete.
- Auditoria de integridad de artefactos: emplear `byte_exact_report.json` como ejemplo de verificacion por hash de conversiones de formato.
- Punto de partida para ediciones adicionales: el parche deja `W1` y `b1` sin tocar, lo que permite explorar si nuevas ediciones en esas capas producen mejoras complementarias.

## Benchmarks y rendimiento

| Metrica | Original | Editado |
|---|---:|---:|
| Retorno medio (2.000 episodios retenidos) | 52,13 | 75,74 |
| Diferencia pareada | — | +23,61 ± 1,21 |
| Episodios mejores / peores | — | 1.260 / 606 |
| Control de edicion aleatoria del mismo tamano | 0,92 | +74,82 ± 0,92 |

Veredicto del informe original: confirmado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no aplican por tratarse de un agente de RL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para el parche y el MLP base; no requiere GPU dedicada.
- GPU recomendadas: no aplica; la inferencia del MLP cabe en CPU sin problema.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: aplicacion del parche con `wspflow` (`wspflow.apply_to_hf_model`) y ejecucion del MLP resultante en el entorno MinAtar; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Retorno medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wspbase/minatar-seaquest-policy-fix | 32 entradas editadas | no aplica | 75,74 | CC BY 4.0 | Hugging Face (0 descargas) |
| Ahmedn1/wsplab-patch-minatar-seaquest (original) | 32 entradas editadas | no aplica | 75,74 | CC BY 4.0 | Hugging Face |
| Base MLP de GPT-6 Astra (Experimento 5) | no disponible | no aplica | 52,13 | CC BY 4.0 | Referenciado en el paper |

No se dispone de otros agentes MinAtar Seaquest comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo funciona sobre el checkpoint base exacto fijado por SHA-256; aplicarlo a otro base invalida la verificacion byte-exacta.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- Dependencia de la libreria `wspflow` y de la version concreta del MLP base; cambios en el base rompen la reproducibilidad.
- El parche modifica solo 32 entradas; no se documenta el recuento total de parametros del MLP ni el impacto de editar otras capas.
- Evaluacion limitada a 2.000 episodios retenidos en un unico entorno; no hay datos de generalizacion a otras variantes de Seaquest o MinAtar.
- Riesgo de sobreajuste al conjunto de evaluacion no descartado por el autor en la informacion disponible.
- Licencia CC BY 4.0 permite uso comercial con atribucion; requiere citar al autor original (Ahmed Dawod) y el paper de referencia.
- Repo con 0 descargas y 0 likes: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/wspbase/minatar-seaquest-policy-fix
- Modelo original: https://huggingface.co/Ahmedn1/wsplab-patch-minatar-seaquest
- Informe de evaluacion: https://huggingface.co/Ahmedn1/wsplab-patch-minatar-seaquest/blob/5b6181a191c9ac43597c405ee94cf4f2d742fc64/evidence/report.md
- Repositorio wsplab: https://github.com/Ahmedn1/wsplab
- Blog *Sparks of Weight-Space Programming*: https://rikiyat.github.io/blog/weight-space-programming/
- Informe byte-exacto: https://huggingface.co/wspbase/minatar-seaquest-policy-fix/blob/main/byte_exact_report.json
