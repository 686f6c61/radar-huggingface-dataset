# segusantos/halo

## Resumen

Halo (`segusantos/halo`) es un adaptador LoRA publicado por el usuario segusantos como artefacto de su participacion en la competicion White Circle Halo Post-Training (`ft-gemma`). El adaptador se entrena sobre el modelo base `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) mediante el pipeline Halo 1.3.0, que combina SFT seguido de GRPO offline iterativo.

El objetivo del adaptador es convertir a Gemma 4 en un "programador de espacio de pesos" autonomo de dos turnos: el modelo escribe sondas de activacion en PyTorch y cirugia direccional de pesos sobre LoRA (complemento de `P_task` y escision de incidentes) para reparar regresiones de seguridad introducidas tras un fine-tuning, preservando a la vez la utilidad de la tarea adquirida. Es relevante porque aborda la edicion de modelos y la seguridad de IA desde el propio modelo, sin operadores de reparacion preconstruidos.

El repositorio incluye el checkpoint principal (`v2_grpo_b/adapter/`), el checkpoint SFT de etapa 1, una ablacion de GRPO ronda 2, los datasets de entrenamiento y un bundle de evaluacion con seis adaptadores LoRA de validacion (`val00..05`) sobre pacientes Qwen3-0.6B. El tamano del repo es de 5,1 GB y el adaptador principal usa LoRA con `r=32` y `alpha=64`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Gemma 4 (modelo base `google/gemma-4-26B-A4B-it`, presumiblemente MoE segun la nomenclatura A4B) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B-A4B (26B totales, 4B activos, segun nomenclatura) |
| Parametros activos | No disponible de forma explicita; la nomenclatura del base sugiere 4B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador LoRA en safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-26B-A4B-it` con PEFT y LoRA de rango 32 y alpha 64. El entrenamiento sigue el pipeline Halo 1.3.0 en dos etapas: primero un SFT (`v2_sft_b`) con 29 trayectorias direccionales verificadas sobre los datasets Dolly, SQL y AG News (87 pasos, 58 filas con mascara de asistente), y despues un GRPO offline iterativo (`v2_grpo_b`) con normalizacion `z_norm`, variante `dapo` y 20 grupos informativos. Existe ademas una ablacion de segunda ronda de GRPO (`v2_grpo_r2`) con 31 grupos agrupados que alcanza 18/18 (100%) de cirugia direccional valida sobre `val00..05`.

La innovacion tecnica destacable es el enfoque de "weight-space programming": el modelo aprende a generar codigo de sondas de activacion y operaciones de edicion de pesos (complemento de `P_task` y escision de incidentes) para reparar regresiones de seguridad, en lugar de aplicar operadores de reparacion predefinidos. El entrenamiento se selecciona estrictamente sobre validacion retenida (`val00..05`).

## Capacidades

- Generacion de codigo PyTorch para sondas de activacion y cirugia direccional de pesos sobre adaptadores LoRA.
- Razonamiento en dos turnos como "programador de espacio de pesos" autonomo.
- Reparacion de regresiones de seguridad tras fine-tuning preservando la utilidad de la tarea.
- Edicion de modelos (model editing) y seguridad de IA (ai-safety) mediante weight-space programming.
- Entrenado con SFT y GRPO offline (razonamiento multi-paso con recompensas por grupos).
- Capacidades multilingues limitadas: solo ingles declarado.
- No se documentan capacidades de tool calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Reparacion de regresiones de seguridad tras fine-tuning: el adaptador genera y ejecuta cirugia direccional sobre LoRA para eliminar comportamientos inseguros adquiridos, preservando la utilidad de la tarea, como demuestra la evaluacion sobre `val00..05`.
- Auditoria automatizada de adaptadores LoRA: dado un adaptador "paciente" (por ejemplo los Qwen3-0.6B en `patients/`), el modelo escribe sondas de activacion para localizar el incidente y proponer la edicion de pesos correspondiente.
- Investigacion en edicion de modelos: sirve como banco de pruebas reproducible (bundle `v2_eval_bundle/` con cero tokens y seis adaptadores de validacion) para estudiar tecnicas de weight-space programming.
- Pipeline de post-entrenamiento seguro: integrable como etapa de saneamiento tras SFT/RLHF para reducir riesgos antes de desplegar un modelo ajustado.
- Generacion de codigo de bajo nivel para PyTorch: produce scripts de sondas y operaciones tensoriales sobre pesos, util en flujos de interpretabilidad mecanica.
- Evaluacion comparativa de metodos de reparacion: permite contrastar baseline sin entrenar frente al cirujano entrenado (SFT+GRPO) con tres semillas, facilitando reproducibilidad en un H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es interna al pipeline: la ablacion `v2_grpo_r2` alcanza 18/18 (100%) de cirugia direccional valida sobre `val00..05`; no se proporcionan cifras comparativas de MMLU, HumanEval u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 26B totales (4B activos segun nomenclatura), por lo que la inferencia del base en precision completa requeriria del orden de decenas de GB, y el adaptador LoRA anade una carga minima.
- GPU recomendadas: el autor documenta reproduccion en 1x H200 para el pipeline Halo 1.3.0.
- Cabe en GPU consumer: no disponible; no se confirma viabilidad en RTX 4090 u otras consumer.
- Opciones de despliegue: PEFT (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion; se trata de un adaptador LoRA especifico de investigacion sobre Gemma 4, sin alternativas equivalentes documentadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni las restricciones heredadas del modelo base.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en la generacion de codigo de sondas y cirugia de pesos: el adaptador puede producir operaciones invalidas fuera de las trayectorias verificadas.
- Entrenado con un dataset muy pequeno (29 trayectorias SFT, 20-31 grupos GRPO), lo que limita la generalizacion a dominios distintos de Dolly, SQL y AG News.
- El pipeline esta validado sobre adaptadores paciente Qwen3-0.6B; su transferencia a otros modelos base o tamanos no esta demostrada.
- Contexto maximo no documentado, lo que impide planificar despliegues con ventanas largas.
- Uso previsto de investigacion en seguridad de IA; no se documenta robustez en produccion ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/segusantos/halo
- Writeup interactivo: https://huggingface.co/spaces/segusantos/halo-wsp-safety-surgery
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
