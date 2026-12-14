# shreku/policyforge-gptoss-20b-m1-3-harmony

## Resumen

PolicyForge GPT-OSS-20B M1-3 Harmony es un adaptador LoRA (PEFT) entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16` por el autor `shreku` como submission para la competicion White Circle Halo 2026 (track `ft-gpt-oss`). El objetivo del modelo no es la generacion de texto generica, sino la compilacion de politicas: dado un documento de politica escrito y un esquema de casos tipados, el adaptador compila cada version de la politica en una funcion Python restringida y determinista `decide(case)` que se valida en un sandbox AST (C1/B1).

El modelo se entrena con el framework Halo 1.3.0 (SMPO) sobre un dataset de 801 filas denominado Variant D, nativo de Harmony, con un 16% de llamadas a herramientas positivas formateadas con el canal `commentary` en el token 0. Con un LoRA de rango 16 sobre las proyecciones de atencion (q, k, v, o), el adaptador consigue recuperar la capacidad de tool calling del base (del 32,50% en M1-1 y 53,75% en M1-2 hasta 86,25-87,50%) y mejorar la compilacion de politicas en el split `dev-hard` en 15 puntos porcentuales.

Es relevante ahora porque demuestra que adaptadores LoRA pequenos sobre modelos de 20B pueden especializarse en tareas de compilacion simbolica verificable con ejecucion, manteniendo capacidades generales, y documenta hallazgos tecnicos sobre determinismo de MXFP4 frente a BF16 y preservacion de attention sinks en Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base GPT-OSS-20B) con adaptador PEFT LoRA (r=16, alpha=32, dropout=0.0) sobre q_proj, k_proj, v_proj, o_proj |
| Parametros totales | 20B (modelo base); adaptador LoRA no cuantificado en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (mencionado en la model card para inferencia cuantizada); BF16 para el base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gpt-oss-20b-BF16` (revision fijada `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`). El entrenamiento usa Halo 1.3.0 con SMPO, `reset_sinks=false` y atencion eager en Blackwell (`sm_120`), con dos semillas (`s303` y `s101`). El dataset de entrenamiento tiene 801 filas (Variant D, Harmony-native) con un 16% de llamadas a herramientas positivas con formato exacto `<|channel|>commentary` en el token 0.

La model card documenta tres hallazgos arquitectonicos: (1) la inferencia cuantizada en MXFP4 muestra una varianza run-to-run de 17,71 pp en evaluacion greedy, mientras que BF16 tiene 0,00 pp de deriva; (2) en Blackwell `sm_120` los learnable attention sinks requieren `attn_implementation: eager` y `reset_sinks=false` durante el entrenamiento; (3) un run BF16 V9.4 que elimino `<|channel|>analysis` en el harvest colapso Tool-Use-80 a 0,4375 y fue descartado. El adaptador fijado tiene SHA-256 `941169ab26f0300c66e6ab78f27ee2c568c6a2f1a65ec9fb0ee76aa03bc4a916`.

## Capacidades

- Compilacion de politicas: genera funciones Python restringidas y deterministas `decide(case)` a partir de politicas escritas y esquemas de casos tipados.
- Tool calling con formato Harmony: emite llamadas a herramientas con el canal `commentary` en el token 0 (47-48 de 48 llamadas correctas en Tool-Use-80).
- Razonamiento multi-paso y preservacion del canal `analysis` de Harmony.
- Generacion de texto en ingles.
- Verificacion por ejecucion: las funciones compiladas son ejecutables en sandbox AST (100% ejecutables en `dev` 3-seed mean).
- Capacidades generales retenidas tras el fine-tuning (B6 Macro 81,03% frente a 78,00% del base).

## Casos de uso

- Compilacion de politicas regulatorias a codigo ejecutable: el modelo transforma una politica escrita y un esquema de casos en una funcion `decide(case)` determinista que se puede validar en CI/CD antes de desplegar, reduciendo el riesgo de interpretaciones ambiguas en produccion.
- Automatizacion de evaluaciones de cumplimiento: dado un caso tipado, la funcion compilada decide de forma reproducible si cumple la politica, lo que permite auditar decisiones con trazabilidad y sin ver registros de evaluacion durante la compilacion.
- Pipelines de CI/CD para politicas versionadas: cada nueva version de una politica se compila una vez y se compara contra la version anterior en el sandbox AST, detectando regresiones de comportamiento entre versiones.
- Agentes con tool calling en entornos Harmony: el adaptador recupera la emision correcta de llamadas a herramientas en el canal `commentary`, lo que permite integrarlo en agentes que dependen de un formato de canal estricto.
- Asistencia a equipos legales o de compliance: el modelo ayuda a traducir enmiendas de politicas a logica ejecutable y a detectar casos limite mediante la ejecucion de la funcion generada sobre conjuntos de prueba.
- Investigacion en post-training con LoRA y SMPO: el adaptador y su receta sirven como referencia reproducible para especializar modelos de 20B en tareas de compilacion simbolica manteniendo capacidades generales.
- Evaluacion de determinismo en inferencia: los hallazgos sobre MXFP4 frente a BF16 permiten disenar pipelines de evaluacion que eviten la varianza de 17,71 pp observada en cuantizacion MXFP4.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Base E0 | M1-3 s303 | Notas |
|---|---:|---:|---|
| `dev-hard` B1 (J312) | 0,2443 | 0,3943 | +15,00 pp (SIG+ p=0,0125); s101 = 0,4125 |
| `dev` 3-Seed Mean B1 | 0,9138 | 0,9425 | +2,87 pp; 100% ejecutable |
| `Tool-Use-80` Harmony Rescue | 0,9000 | 0,8625 | Recuperado desde M1-1 0,3250 y M1-2 0,5375; s101 = 0,8750; 47-48/48 llamadas |
| `B6` Macro (J312) | 0,7800 | 0,8103 | +3,03 pp frente a base |
| `periodic-probe-48` | no disponible | 0,8160 | Reportado en J312 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 20B en BF16, por lo que se requiere hardware de gama alta o cuantizacion.
- GPU recomendadas: RTX PRO 6000 WS (usada en la evaluacion del autor); Blackwell `sm_120` para entrenamiento con atencion eager.
- Cabe en consumer GPU: no disponible; el modelo base de 20B en BF16 no cabe en GPUs de consumo tipicas sin cuantizacion.
- Opciones de despliegue: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` usada por el autor); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyForge GPT-OSS-20B M1-3 Harmony | 20B (base) + LoRA r=16 | no disponible | dev-hard B1 39,43%; Tool-Use-80 86,25% | apache-2.0 | Hugging Face (adaptador PEFT) |
| `unsloth/gpt-oss-20b-BF16` (base) | 20B | no disponible | dev-hard B1 24,43%; Tool-Use-80 90,00% | apache-2.0 | Hugging Face |
| M1-1 (mismo track) | 20B (base) | no disponible | Tool-Use-80 32,50% | no disponible | no disponible |
| M1-2 (mismo track) | 20B (base) | no disponible | Tool-Use-80 53,75% | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declaran otros idiomas.
- Es un adaptador LoRA: requiere cargar el modelo base `unsloth/gpt-oss-20b-BF16` en la revision fijada para funcionar.
- Los benchmarks son declarados por el autor y estan marcados como `verified: false`; no hay verificacion independiente.
- En `Tool-Use-80` el adaptador (86,25%) queda por debajo del base (90,00%), aunque recupera respecto a M1-1 y M1-2.
- La inferencia cuantizada en MXFP4 presenta 17,71 pp de varianza run-to-run en evaluacion greedy; para resultados reproducibles se recomienda BF16.
- El entrenamiento en Blackwell `sm_120` exige `attn_implementation: eager` y `reset_sinks=false`; otras configuraciones pueden degradar los attention sinks.
- Eliminar el canal `analysis` de Harmony en el harvest colapsa el tool calling (0,4375 en Tool-Use-80), por lo que el formato de canal debe preservarse en produccion.
- Riesgo de alucinacion en la generacion de codigo de politica: aunque el 100% de las funciones en `dev` son ejecutables, la correccion semantica depende de la validacion en sandbox y de casos de prueba.
- Uso comercial permitido por licencia Apache-2.0, pero el modelo esta orientado a una tarea muy especifica (compilacion de politicas) y su rendimiento fuera de ese dominio no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/shreku/policyforge-gptoss-20b-m1-3-harmony
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-gptoss-m1-3-harmony-data
- Dataset de trayectorias de agente: https://huggingface.co/datasets/shreku/policyforge-agent-trajectories
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Framework Halo: https://github.com/whitecircle/halo
- Rama de submission: https://github.com/shrreku/halo/tree/sub/ft-gpt-oss
- Writeup y laboratorio interactivo: https://policyforges.lovable.app
- Post en X: https://x.com/shreyashh_s/status/2132383173707489483
