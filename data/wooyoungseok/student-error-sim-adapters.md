# WooYoungSeok/student-error-sim-adapters

## Resumen

`WooYoungSeok/student-error-sim-adapters` es un repositorio de adaptadores LoRA y perfiles de estudiante en tokens suaves (soft tokens) disenados para simular errores de estudiantes en tareas de programacion. Lo publica WooYoungSeok como material de reproduccion de los experimentos del proyecto de investigacion `Student_error_sim` (commit `7d6734e`), y no como un modelo de proposito general.

El repositorio agrupa doce adaptadores LoRA entrenados sobre dos modelos base distintos (`Qwen/Qwen2.5-Coder-7B-Instruct` y `Qwen/Qwen3.5-9B`) y dos conjuntos de datos de envios reales de estudiantes (CodeWorkout CSEDM S19 y FalconCode). Ademas incluye ocho subcarpetas con `profile.pt`, que no son adaptadores LoRA sino cabezas de proyeccion que generan 16 tokens suaves condicionados por el estado de un LSTM de knowledge tracing.

Su relevancia es acotada pero especifica: sirve a investigadores en modelado de estudiantes y en evaluacion de tutores de programacion que necesiten reproducir resultados de simulacion de errores con modelos de codigo de 7B y 9B parametros, con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers decoder-only de Qwen; perfiles de 16 tokens suaves sobre modelo congelado |
| Parametros totales | No disponible (depende del adaptador; los perfiles `Latent` y `Mastery+*` tienen 29.738.496 parametros entrenables; los `Constant`, 57.344) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | 8-bit y bf16 en el entrenamiento; no se documentan cuantizaciones GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) y `profile.pt` (state dict PyTorch) |

## Arquitectura y entrenamiento

Los adaptadores LoRA se entrenaron con PEFT sobre `Qwen/Qwen2.5-Coder-7B-Instruct` en dos regimenes: SFT en 8-bit (familia `sft_*`) y GRPO con referencia KL igual al modelo SFT (familia `kaser_sftref_*`, metodo KASER), ambos sobre envios reales de estudiantes de CodeWorkout y FalconCode. La familia `ours_*` se entreno en bf16 sobre el mismo base, con y sin feedback, en dos variantes (`feedback` con perdida recortada y `feedback_v3`), y la familia `ours_q35_*` replica el esquema con feedback sobre `Qwen/Qwen3.5-9B` en bf16.

Los perfiles de tokens suaves no modifican los pesos del base: una proyeccion aprende a emitir 16 tokens suaves que se concatenan al prompt del `Qwen/Qwen2.5-Coder-7B-Instruct` congelado. La variante `Latent` condiciona esos tokens al estado de 512 dimensiones de un LSTM de knowledge tracing previo al envio; `Constant` usa los mismos tokens para todos los estudiantes como control; `Mastery+Latent` y `Mastery+Errors+Latent` anaden niveles de dominio y descripciones de errores previos como texto en el prompt. Los datos de entrenamiento son envios reales de estudiantes, por lo que los adaptadores pueden reproducir codigo de estudiante.

## Capacidades

- Simulacion de envios de estudiantes de programacion condicionada por el perfil del estudiante (historial, dominio, errores previos).
- Generacion de codigo con errores plausibles de estudiante, no de codigo correcto.
- Condicionamiento por estado latente de knowledge tracing mediante 16 tokens suaves (variantes `soft_*`).
- Comparacion controlada de condiciones de historial: `Latent`, `Constant`, `Mastery+Latent`, `Mastery+Errors+Latent`.
- Soporte de dos modelos base: `Qwen2.5-Coder-7B-Instruct` (7B) y `Qwen3.5-9B` (9B).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de resultados de evaluacion: cargar cada adaptador con `PeftModel.from_pretrained` y ejecutar las configuraciones de decodificacion de `outputs/generations/<run>.jsonl.json` para replicar las ejecuciones de `outputs/eval/`.
- Investigacion en tutoria de programacion: generar envios simulados con errores realistas para entrenar o evaluar sistemas de feedback automatico sobre CodeWorkout y FalconCode.
- Evaluacion de knowledge tracing: usar los perfiles `soft_latent_*` para inyectar el estado del LSTM (512-d) en el prompt y medir la NLL de codigo real de estudiantes en validacion.
- Estudios de ablacion de historial: comparar `soft_constant_*` (control sin historial individual) frente a `soft_latent_*` y `soft_mastery_errors_latent_*` con la misma configuracion de decodificacion.
- Analisis de metodos de alineacion: comparar SFT (KASER), GRPO con referencia SFT y las variantes `ours_*` con y sin feedback sobre el mismo split de estudiantes (`student_seed0`).
- Extension a modelos base mayores: reutilizar los adaptadores `ours_q35_*` entrenados sobre `Qwen3.5-9B` para estudiar el efecto del escalado del base en la simulacion de errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta NLL de validacion para los perfiles de tokens suaves:

| Perfil | Dataset | NLL validacion | Paso |
|---|---|---|---|
| `soft_latent_codeworkout` | CodeWorkout | 0,349 | 1578 |
| `soft_latent_falconcode` | FalconCode | 0,873 | 3510 |
| `soft_constant_codeworkout` | CodeWorkout | 0,388 | 2630 |
| `soft_constant_falconcode` | FalconCode | 1,163 | 3510 |
| `soft_mastery_latent_codeworkout` | CodeWorkout | 0,351 | 1578 |
| `soft_mastery_latent_falconcode` | FalconCode | 0,884 | 3510 |
| `soft_mastery_errors_latent_codeworkout` | CodeWorkout | 0,347 | 1315 |
| `soft_mastery_errors_latent_falconcode` | FalconCode | 0,896 | 3510 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del base. Para `Qwen2.5-Coder-7B-Instruct` en bf16 se necesita en torno a 14-16 GB de VRAM (estimacion estandar, no reportada por el autor); en 8-bit, en torno a 8-9 GB.
- GPU recomendadas: no especificadas en la informacion disponible.
- Encaje en GPU de consumo: no documentado; el base de 7B en 8-bit es compatible en principio con GPUs de 12-16 GB, pero el autor no lo confirma.
- Opciones de despliegue: `transformers` + `peft` (unico flujo documentado en la model card). Para la familia `kaser_sftref_*` es necesario fusionar antes el adaptador `sft_*` con `student_error_sim/simulator/merge_sft_adapter.py` y cargar el modelo fusionado en 8-bit. Para los perfiles de tokens suaves, `load_profile` de `student_error_sim/simulator/soft_profile.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de simulacion de errores de estudiantes de programacion con adaptadores LoRA sobre bases Qwen.

## Limitaciones y advertencias

- Sesgos conocidos: los adaptadores se entrenaron con envios reales de estudiantes de CodeWorkout CSEDM S19 y FalconCode; pueden reproducir codigo de estudiante y heredar los sesgos de esas poblaciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el uso previsto es generacion de codigo con errores, no respuestas factuales.
- Limitaciones de contexto o idioma: no disponibles; el contexto y los idiomas dependen del modelo base.
- Restricciones de licencia: Apache 2.0 en el repositorio, pero el uso comercial debe cumplir tambien la licencia de los modelos base (`Qwen/Qwen2.5-Coder-7B-Instruct` y `Qwen/Qwen3.5-9B`).
- Los adaptadores `kaser_sftref_*` no cargan sobre el base plano: requieren fusionar antes el `sft_*` correspondiente y mantener la ruta local original que figura en `adapter_config.json`.
- Los perfiles `soft_*` no son adaptadores LoRA; cargarlos con `PeftModel` no funciona. Requieren `profile.pt` y `config.json` en una misma carpeta y los estados LSTM de `data/kt/<dataset>/kaser/seed0/hidden.npz` del repositorio de GitHub.
- El repositorio se publica solo para reproducir `outputs/eval/`; el autor indica que no hay entrenamiento adicional previsto.
- El split de estudiantes es `student_seed0`, por lo que las conclusiones estan limitadas a ese split.

## Enlaces

- Hugging Face: https://huggingface.co/WooYoungSeok/student-error-sim-adapters
- Repositorio GitHub: https://github.com/WooYoungSeok/Student_error_sim (commit `7d6734e`)
- Modelo base 1: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base 2: https://huggingface.co/Qwen/Qwen3.5-9B
