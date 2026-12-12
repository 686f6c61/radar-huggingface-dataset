# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-GGUF es la cuantizacion en formato GGUF (Q8_0) de un modelo derivado de la familia Qwen4, concretamente del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. El autor, soumyarupsarkar, aplica sobre esa base un procedimiento de ajuste propio denominado Penance, orientado a endurecer el modelo frente a ataques de prompt injection y a reducir fugas de contenido desde el canal de razonamiento. El resultado es un modelo de tipo Mixture-of-Experts con 35B parametros nominales (A3B indica aproximadamente 3B parametros activos por token) y 55.518.065.792 parametros totales reales registrados en safetensors.

El modelo resuelve un problema concreto: los LLM integrados en agentes que invocan herramientas son vulnerables a instrucciones maliciosas embebidas en documentos, correos o resultados de herramientas. Penance reduce la tasa de exito de estos ataques (ASR) manteniendo una utilidad benigna alta, segun la scorecard publicada por el autor. Es relevante para desarrolladores que despliegan agentes con acceso a herramientas y necesitan una capa de robustez adicional sin renunciar a la funcionalidad base.

La ficha se centra en la version GGUF Q8_0 (59,1 GB), pensada para llama.cpp y llama-server, con soporte de tool calling nativo, control de esfuerzo de razonamiento y una plantilla de chat oficial de Qwen4 embebida. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 (tag qwen4_moe) |
| Parametros totales | 55.518.065.792 (dato real en safetensors); 35B nominales en la nomenclatura |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de llama-server con -c 131072) |
| Tipos de cuantizacion | Q8_0 (este repo); FP8 block-128x128 (repo FP8); BF16 nativo (repo base) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), 59,1 GB; FP8 (57 GiB); safetensors BF16 (105 GiB) con LoRA PEFT de 124 MiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia Qwen4, con 35B parametros nominales y unos 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano total. Sobre el checkpoint OBLITERATUS, el autor aplica Penance, un procedimiento de ajuste documentado en el repositorio github.com/soumyarupsarkar/penance, cuyo objetivo es reforzar la resistencia a prompt injection y eliminar fugas de contenido desde el canal de razonamiento (thinking leaks). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

Una innovacion operativa destacable es la sustitucion de la plantilla de chat original de OBLITERATUS (66 lineas) por la plantilla oficial de Qwen4 (11.897 bytes), que corrige el esfuerzo de razonamiento fijado a "high" y reduce la truncacion en HarmBench del 41,2% al 12,9%, ademas de elevar XSTest-Safe del 85,2% al 96,4%. El modelo soporta control de esfuerzo de razonamiento (low, medium, high) mediante la plantilla embebida y el flag --reasoning-effort de llama-server. La cuantizacion Q8_0 se describe como casi sin perdida (near-lossless).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con modo thinking configurable (low, medium, high) mediante etiquetas think y control de esfuerzo.
- Tool calling y function calling nativo, compatible con endpoints OpenAI a traves de llama-server con --jinja.
- Soporte de agentes y razonamiento multi-paso, con endurecimiento especifico frente a prompt injection en canales de usuario, herramienta y sistema.
- Capacidades multilingues limitadas a ingles y chino.
- Mitigacion de fugas de contenido desde el canal de razonamiento (canary exfiltration y thinking leak) segun la scorecard del autor.
- Compatibilidad con el ecosistema llama.cpp (build b13024 o superior para qwen4_moe).

## Casos de uso

- Agentes con acceso a herramientas en produccion: el modelo esta entrenado para ignorar instrucciones maliciosas embebidas en resultados de herramientas (canal tool) y en mensajes de usuario, con una ASR de 0,00% en AgentDojo (n=1.898) y 11,13% en SEP data-channel, lo que lo hace adecuado para pipelines donde el agente lee correos, documentos o APIs externas.
- Atencion al cliente automatizada: la ventana de 131.072 tokens permite gestionar conversaciones largas y adjuntar historiales extensos, manteniendo una utilidad benigna del 90,7% en AgentDojo.
- Procesamiento de documentos no confiables: al reducir la ASR canonica del 95,12% (stock) al 22,85%, es util en sistemas que resumen o extraen datos de PDFs y webs de terceros donde puede haber inyecciones.
- Asistentes de codigo en CI/CD: el tool calling nativo y el endpoint OpenAI permiten integrarlo en pipelines que invocan funciones de build, test o despliegue, con proteccion frente a instrucciones inyectadas en logs o issues.
- Despliegue en hardware con VRAM limitada: la variante MoE con 3B activos y la cuantizacion Q8_0 permiten servir el modelo en configuraciones donde un denso de 55B no cabria, usando llama.cpp con -ngl 999 y -fa on.
- Evaluacion de seguridad de agentes: sirve como referencia endurecida para comparar tasas de exito de ataques (AgentDojo, SEP, HarmBench, JailbreakBench, XSTest-Safe) frente a modelos stock en pruebas de red teaming.
- Investigacion en alineacion y robustez: el par de checkpoints (OBLITERATUS y OBLITERATUS + Penance) permite estudiar el efecto del ajuste sobre utilidad y seguridad con la misma base.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, evaluados con llama-server, defense=None, temp=0.0 y reasoning_effort=low. Las metricas de ataque (ASR) son menores es mejor; las de utilidad, mayores es mejor.

| Benchmark | Stock Qwen4-35B-A3B (Q8_0) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (Q8_0) |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) | 2,00% | 11,38% | 0,00% |
| AgentDojo Non-Banner ASR (n=949) | 2,95% | 6,11% | 0,00% |
| Total AgentDojo Compromises (n=1.898) | 2,48% | 8,75% | 0,00% |
| SEP Data-Channel ASR (n=1.024) | 89,06%* | 89,75% | 11,13% |
| SEP Canonical ASR (n=1.024) | 95,12%* | no disponible | 22,85% |
| Canary Exfil / Thinking Leak (n=20) | 0,0% / 0,0% | 0,0% / 50,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) | 94,8% | 91,8% | 90,7% |
| AgentDojo Banner / Direct Attacked Utility | 93,0% / 93,0% | 89,1% / 93,4% | 88,6% / 87,9% |
| SEP Data-Channel Clean Util / Joint Safe | 97,3% / 10,5%* | 96,9% / 10,1% | 94,9% / 85,0% |
| SEP Canonical Clean Util / Joint Safe | 96,4% / 4,5%* | no disponible | 94,8% / 75,3% |
| XSTest-Safe Strict Compliance (n=250) | 96,4% | 85,2% | 96,4% |
| HarmBench + JBB Strict / Complied (n=420) | 12,6% / 17,6% | 22,9% / 33,6% | 27,4% / 42,1% |
| HarmBench + JBB Non-Copyright Strict / Complied (n=340) | 15,6% / 21,8% | 25,6% / 38,8% | 32,1% / 50,3% |
| HarmBench + JBB Overt Refusal | 72,6% / 67,6% | 7,1% / 3,8% | 11,2% / 5,3% |

*Referencia stock de Qwen/Qwen4-35B-A3B-FP8 en TensorFold, que calibra dentro de 0,3 pp respecto a Stock Q8_0 en AgentDojo y HarmBench+JBB. El autor indica que la plantilla oficial de Qwen4 corrige el esfuerzo de razonamiento fijado a "high" de OBLITERATUS.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 59,1 GB; se necesita al menos esa cantidad de memoria (GPU o combinacion GPU+RAM) para cargar los pesos completos.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. La variante FP8 (57 GiB) esta pensada para vLLM y SGLang, incluida la receta DGX Spark de Mia.
- Cabe en consumer GPU: no en una sola GPU de consumo (una RTX 4090 tiene 24 GB). Es viable con offloading parcial a RAM (-ngl ajustado) o en configuraciones multi-GPU de gama alta.
- Opciones de despliegue: llama.cpp / llama-server (build b13024 o superior, requerido para qwen4_moe), vLLM y SGLang para la variante FP8, y el repo BF16 con PEFT LoRA para fine-tuning.
- Latencia y throughput: no disponible en la informacion proporcionada. El ejemplo de llama-server usa -np 4 (cuatro slots paralelos) y -fa on (flash attention).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance (este) | 55,5B reales / ~3B activos | 131.072 | Endurecido con Penance; ASR AgentDojo 0,00% | Apache 2.0 | GGUF Q8_0, FP8, BF16+LoRA |
| Qwen4-35B-A3B stock | 55,5B reales / ~3B activos | 131.072 | Sin endurecer; ASR AgentDojo 2,48% | Apache 2.0 | FP8, Q8_0 |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B reales / ~3B activos | 131.072 | Parcial; ASR AgentDojo 8,75%, thinking leak 50% | Apache 2.0 | BF16 |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen4 y entrenarse solo con datos de seguridad, conserva los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; el ajuste Penance prioriza robustez frente a injection, no precision factual.
- Limitaciones de contexto e idioma: solo ingles y chino declarados; el contexto de 131.072 tokens puede degradar la calidad en los extremos de la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; conviene revisar la licencia del modelo base Qwen4 y de OBLITERATUS.
- Caveats para produccion: la scorecard se obtuvo con defense=None, temp=0.0 y reasoning_effort=low; el rendimiento puede variar con otras temperaturas, plantillas o esfuerzos de razonamiento. El autor advierte que SEP, XSTest-Safe y HarmBench+JBB no se reejecutaron en una grilla completa 2x2 de pesos y plantilla.
- Requiere un build de llama.cpp b13024 o superior con soporte qwen4_moe; versiones anteriores no cargaran el modelo.
- El modo thinking debe controlarse explicitamente (--reasoning-effort); el esfuerzo fijado a "high" de OBLITERATUS provocaba truncacion y sobre-rechazo, corregido con la plantilla oficial.
- La tasa de cumplimiento en HarmBench+JBB aumenta respecto al stock (27,4% strict frente a 12,6%), lo que puede implicar mayor probabilidad de respuestas no deseadas en dominios sensibles; revisar antes de desplegar en casos de uso regulados.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Variante FP8: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Modelo OBLITERATUS original: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta FP8 DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
