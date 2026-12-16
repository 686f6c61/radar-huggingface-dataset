# ThakurLabsAI/RCA-Verifiable-Continual-Agent-Architecture

## Resumen

RCA-PROOF-001 es una release de investigación experimental publicada por ThakurLabsAI que combina un adaptador PEFT LoRA para el modelo base Qwen/Qwen3-4B con el código fuente de RCA (Proof-Carrying Architecture for Verifiable Self-Improvement in Tool-Using Agents). No es un modelo fundacional nuevo: el adaptador LoRA (rango 8, alpha 16, dropout 0.05) es el único checkpoint validado incluido y su función es habilitar generación de texto ordinaria sobre Qwen3-4B, mientras que la arquitectura de verificación, admisión de experiencias y control de actualizaciones se distribuye como código Python en `rca_source/`.

El problema que aborda RCA es el control de cómo un agente registra sus propias experiencias de uso de herramientas, las verifica mediante pruebas de integridad y replay independiente, las admite en entrenamiento y gobierna las actualizaciones del modelo con promoción condicionada a desarrollo y rollback. La relevancia actual reside en su enfoque de "proof-carrying" para aprendizaje continuo verificable en agentes, con evidencia empírica preliminar sobre un benchmark offline determinista (ToolMisuseBench) en dos semillas.

La release incluye un único adaptador recuperado y validado (`cycle1_verified`, semilla 20261211) seleccionado porque ninguno de los candidatos de Ciclo 2 superó la puerta de promoción predeclarada. El adaptador no demuestra superioridad consistente en éxito de tarea y el archivo original de múltiples adaptadores estaba truncado, por lo que se excluyeron los adaptadores incompletos o con metadatos de semilla conflictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre Qwen/Qwen3-4B (transformer decoder-only del modelo base) |
| Parametros totales | No disponible (el adaptador LoRA contiene 504 tensores SafeTensors; el modelo base Qwen3-4B no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (código RCA y pesos del adaptador; el modelo base Qwen3-4B mantiene su licencia upstream) |
| Formato de pesos | SafeTensors (adaptador PEFT LoRA, 66.126.768 bytes, 504 tensores) |

## Arquitectura y entrenamiento

El componente modelo es un adaptador LoRA de rango 8, alpha 16 y dropout 0.05 montado sobre Qwen/Qwen3-4B en la revisión fijada `1cfa9a7208912126459214e8b04321603b3df60c`. El adaptador se entrenó a partir de experiencias admitidas por el pipeline RCA y corresponde a la condición `cycle1_verified` con semilla 20261211. El repositorio también incluye el código fuente de RCA bajo `rca_source/`, que implementa construcción y verificación de integridad de registros de experiencia con sellos criptográficos, vinculación de tarea, conjunto de herramientas, entorno y verificador, replay independiente con comprobaciones de oráculo y postcondiciones, admisión de experiencias consciente de corrupción con manejo de duplicados, entrenamiento de candidatos desde experiencias admitidas y promoción condicionada a desarrollo con rollback.

La innovación técnica central es el esquema "proof-carrying": cada registro de experiencia lleva una prueba de integridad que se verifica antes de admitirse en entrenamiento. En el experimento offline de dos semillas sobre ToolMisuseBench, la admisión proof-carrying de RCA admitió 0/130 instancias de registro corruptas inyectadas bajo seis mecanismos de corrupción post-generación, frente a 28/130 de replay-only y 130/130 de ingesta ingenua. RCA retuvo 155/155 registros limpios válidos no afectados por la corrupción. La aceptación de pruebas en held-out independiente fue superior a la ingesta cruda en 8,33 puntos porcentuales en la semilla 20261211 y 10,00 puntos en la semilla 20261212, con intervalos de confianza bootstrap pareados del 95 % positivos. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto ordinaria sobre Qwen3-4B al cargar el adaptador LoRA.
- Registro de experiencias de uso de herramientas con sellos de integridad verificables (componente de software RCA, no activado automáticamente al cargar el adaptador).
- Verificación independiente mediante replay y comprobaciones de oráculo y postcondiciones.
- Admisión de experiencias consciente de corrupción con detección de duplicados.
- Entrenamiento de candidatos desde experiencias admitidas y control de promoción/rollback condicionado a desarrollo.
- Soporte de tool calling y agentes de múltiples pasos a través del pipeline RCA y del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base Qwen3-4B).
- Modo de razonamiento "thinking": no disponible en la información proporcionada (depende del modelo base).

## Casos de uso

- Investigación en aprendizaje continuo verificable: el repositorio permite reproducir el experimento de integridad de registros con `python rca_source/examples/record_integrity_demo.py` y ejecutar la batería de tests con `pytest -q rca_source/tests`, sirviendo como base para estudiar mecanismos de admisión de experiencias en agentes.
- Auditoría de pipelines de agentes en producción: el componente de verificación de integridad y replay independiente puede adaptarse para validar registros de experiencia antes de incorporarlos a ciclos de fine-tuning, reduciendo la contaminación por datos corruptos.
- Evaluación de robustez frente a corrupción de datos: el benchmark ToolMisuseBench y los seis mecanismos de corrupción post-generación permiten medir la resistencia de esquemas de ingesta (proof-carrying frente a replay-only frente a ingesta ingenua).
- Desarrollo de agentes con tool calling gobernados: el código RCA vincula tarea, conjunto de herramientas, entorno y verificador, lo que permite construir agentes que solo promocionan actualizaciones tras superar compuertas de desarrollo predeclaradas.
- Prototipado de mecanismos de rollback en modelos ajustados: el controlador de actualizaciones de RCA puede integrarse en pipelines de fine-tuning continuo para revertir candidatos que no superen las compuertas de promoción.
- Base para experimentos académicos reproducibles: el repositorio incluye la fuente del manuscrito y los resultados agregados en `evaluation/RCA_PROOF_001_aggregate_results.json`, útil para replicar y extender el estudio P-001 con datos propios obtenidos legalmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K) en la información disponible. La evidencia empírica incluida se limita al experimento offline P-001 sobre ToolMisuseBench en dos semillas:

| Metrica | RCA proof-carrying | Replay-only | Ingesta ingenua |
|---|---|---|---|
| Registros corruptos admitidos (de 130) | 0/130 | 28/130 | 130/130 |
| Registros limpios retenidos (de 155) | 155/155 | No disponible | No disponible |
| Aceptación de pruebas en held-out (semilla 20261211) | +8,33 pp frente a ingesta cruda | No disponible | Referencia |
| Aceptación de pruebas en held-out (semilla 20261212) | +10,00 pp frente a ingesta cruda | No disponible | Referencia |

Advertencias del autor: los efectos sobre éxito de tarea variaron entre semillas; replay-only obtuvo mayor éxito de tarea que la condición proof-attacked en ambas semillas; ningún candidato de Ciclo 2 superó la puerta de promoción; la cobertura de recuperación de memoria en held-out fue cero; ambas semillas comparten una única cohorte pública de 120 tareas; solo se evaluó Qwen3-4B y un único benchmark offline determinista. El experimento original de dos semillas no puede reproducirse exactamente con el repositorio público porque los insumos históricos de bootstrap y las trayectorias a nivel de tarea son privados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 66,1 MB en SafeTensors, pero el modelo base Qwen3-4B debe descargarse aparte (varios gigabytes) y la memoria en tiempo de ejecución depende del dtype y del mapeo de dispositivos.
- GPU recomendadas: no disponible en la información proporcionada; el autor recomienda GPU y el código de ejemplo usa `torch.float16` si hay CUDA disponible y `torch.float32` en caso contrario, con `device_map="auto"`.
- Cabe en GPU de consumo: no disponible de forma explícita; depende del modelo base Qwen3-4B y de la cuantización elegida, que no se documenta en la información proporcionada.
- Opciones de despliegue: carga mediante `peft` y `transformers` (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`), con `quickstart.py` y `requirements-inference.txt` incluidos en el repositorio. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con modelos alternativos de la misma categoría (adaptadores LoRA para agentes con tool calling o arquitecturas de aprendizaje continuo verificable). El propio autor indica que solo se evaluó Qwen3-4B y un único benchmark offline determinista, y que el adaptador incluido no demuestra superioridad consistente en éxito de tarea frente a otras condiciones del experimento.

## Limitaciones y advertencias

- Release de investigación experimental: no es un modelo fundacional ni un producto listo para producción.
- El adaptador LoRA no demuestra superioridad consistente en éxito de tarea; fue seleccionado como padre retenido de Ciclo 1 porque ningún candidato de Ciclo 2 superó la puerta de promoción predeclarada.
- El adaptador incluido no es el candidato de Ciclo 2 atacado con pruebas y no debe interpretarse como evidencia de mejora de tarea.
- El archivo original de múltiples adaptadores estaba truncado; se excluyeron adaptadores incompletos y aquellos con metadatos de semilla conflictivos.
- Las funcionalidades RCA (verificador, pipeline de tool use, compuerta de admisión, controlador de actualizaciones) no se activan automáticamente al cargar el adaptador; requieren ejecutar el código Python de `rca_source/`.
- El experimento P-001 no es exactamente reproducible con el repositorio público porque los insumos históricos de bootstrap y las trayectorias a nivel de tarea son privados.
- La cobertura de recuperación de memoria en held-out fue cero en el experimento.
- Ambas semillas comparten una única cohorte pública de 120 tareas, lo que limita la generalización estadística.
- Los efectos sobre éxito de tarea variaron entre semillas y replay-only superó a la condición proof-attacked en ambas.
- La licencia Apache-2.0 cubre el código RCA y los pesos del adaptador, pero no relicencia el modelo base Qwen3-4B (se aplican los términos upstream), ni los datos/software de ToolMisuseBench, ni la fuente del manuscrito, ni las dependencias de terceros.
- Los pesos del modelo base Qwen3-4B no se incluyen en el repositorio y deben descargarse de forma independiente en la revisión fijada.
- No se dispone de información sobre sesgos, idiomas soportados, cuantizaciones ni rendimiento en benchmarks generales.
- Riesgo de alucinación: no evaluado en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThakurLabsAI/RCA-Verifiable-Continual-Agent-Architecture
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B (revisión fijada `1cfa9a7208912126459214e8b04321603b3df60c`)
- Dataset: https://huggingface.co/datasets/sigdelakshey/ToolMisuseBench
- Resultados agregados (ruta en el repo): `evaluation/RCA_PROOF_001_aggregate_results.json`
- Documentación de resultados (ruta en el repo): `rca_source/docs/RESEARCH_RESULTS.md`
- Aviso de derechos del manuscrito (ruta en el repo): `paper_source/PAPER_RIGHTS_NOTICE.md`
- Licencias y avisos de terceros (rutas en el repo): `LICENSE`, `LICENSE-ADAPTER`, `THIRD_PARTY_NOTICES.md`
