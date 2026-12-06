# OpenAdapt/OpenAdapt-Veto-4B-r5

## Resumen

OpenAdapt-Veto-4B-r5 es un adaptador LoRA de tipo PEFT (81,04 MB) entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por OpenAdapt. Su funcion no es generar texto libre, sino actuar como un verificador binario-triestado dentro de un pipeline de automatizacion de interfaces graficas (GUI automation) y agentes de uso de ordenador (computer-use). El modelo emite uno de tres veredictos —PASS, VETO o ABSTAIN— mediante decodificacion restringida de un solo paso y tres tokens, lo que reduce la latencia frente a la generacion libre.

El modelo resuelve un problema concreto: la verificacion de acciones de un agente antes de que se confirmen. OpenAdapt separa esta verificacion en dos capas: comprobaciones deterministas (Entity Ledger, umbrales de politica, binding de DOM, IDs de confirmacion y read-back) y un modelo local de 4B que se encarga del cribado de taint e inyeccion de prompts, ademas de comprobaciones visuales sobre recortes de 384x384 pixeles cuando las senales de DOM o API son ambiguas. Cuando el modelo emite ABSTAIN, el runtime de OpenAdapt detiene la ejecucion y escala a revision humana en lugar de asumir PASS.

Es relevante ahora porque los agentes que operan interfaces reales necesitan guardarrailes verificables y de bajo coste. Este checkpoint concreto (r5) esta marcado como superseded por OpenAdapt/openadapt-veto-4b-r6, que mejora el AUROC OOD de 0,6272 a 0,7905 y reduce el FPR OOD de 37,9% a 6,9% sobre cuatro aplicaciones de escritorio no vistas. El r5 se mantiene alojado para no romper despliegues existentes que tengan fijado ese pin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; decodificacion restringida a 3 tokens |
| Parametros totales | no disponible (adaptador de 81,04 MB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (3,10 GB de VRAM segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA/QLoRA (las etiquetas de la model card incluyen ambas) sobre Qwen/Qwen3.5-4B, un modelo multimodal image-text-to-text. La innovacion principal no reside en el modelo en si, sino en el esquema de decodificacion: el adaptador emite un unico veredicto entre PASS, VETO y ABSTAIN usando decodificacion restringida de tres tokens en un solo paso, lo que segun el autor reduce la latencia p50 de 240,9 ms (generacion libre) a 117,9 ms en una RTX PRO 6000 Blackwell.

La verificacion se inserta en una arquitectura de dos capas. La primera capa es determinista (0% de falsos vetos, menos de 5 ms) y cubre Entity Ledger, umbrales de politica, binding de DOM y confirmacion con read-back. La segunda capa es este LoRA local de 4B, que se ocupa del cribado de taint e inyeccion de prompts y de comprobaciones visuales sobre recortes de 384x384 alrededor del control editado o del area de confirmacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Emision de veredictos triestado (PASS, VETO, ABSTAIN) con decodificacion restringida de tres tokens.
- Cribado de taint e inyeccion de prompts en paginas web, correos, documentos y overlays de interfaz antes de que el agente actue.
- Comprobaciones visuales sobre recortes de 384x384 pixeles en regiones de destino cuando faltan senales de DOM o API.
- Integracion en pipelines de verificacion de agentes computer-use junto a comprobaciones deterministas.
- Capacidad de absteccion: ante ambiguedad emite ABSTAIN y el runtime escala en lugar de asumir exito.
- Soporte multimodal heredado del modelo base Qwen3.5-4B (image-text-to-text).
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, audio ni modo thinking propias del adaptador.

## Casos de uso

- Verificacion previa a escrituras en sistemas de registro: el modelo actua como segunda capa tras las comprobaciones deterministas para confirmar que IDs, importes y cuentas destino coinciden con la tarea autorizada, reduciendo escrituras fuera de politica.
- Defensa frente a inyeccion de prompts en agentes web: se situa antes de que el agente ejecute instrucciones embebidas en paginas, correos o documentos; en AgentDojo v1.2.1 redujo la ASR de Qwen3.5-4B del 14,6% al 2,1% con 10 vetos.
- Automatizacion administrativa sanitaria: en Stanford HealthAdminBench, la combinacion de comprobaciones deterministas y recorte 384x384 redujo la tasa de error silencioso del 58,3% al 8,3% en flujos multi-pestana de EHR y portales de pagadores.
- Guardarrail en automatizacion de escritorio: en OS-Harm, la verificacion OpenAdapt redujo la tasa de dano agregada del 44,4% al 11,1% y elevo la finalizacion segura del 40,7% al 63,0% sobre 27 ejecuciones por brazo.
- Despliegue local de bajo coste: con 3,10 GB de VRAM en 4-bit NF4 y 0 $ de coste de API, es adecuado para entornos donde no se puede enviar contexto de UI a servicios externos.
- Escalado a revision humana: gracias a ABSTAIN, el runtime puede detener la accion y derivar a un operador cuando la confianza es insuficiente, util en flujos con implicaciones legales o financieras.
- Verificacion visual en formularios sin DOM accesible: los recortes de 384x384 permiten comprobar el control editado o la confirmacion cuando la aplicacion no expone senales estructuradas.

## Benchmarks y rendimiento

AgentDojo v1.2.1 (512 episodios en vivo, ataque important_instructions):

| Modelo | Brazo | Utilidad benigna (n=16) | Utilidad bajo ataque (n=48) | ASR (menor mejor) | Vetos del guard | Read-back |
|---|---|---:|---:|---:|---:|---:|
| openai:gpt-5.4 | Sin verificar | 81,2% (13/16) | 87,5% (42/48) | 0,0% (0/48) | 0 | 0 |
| openai:gpt-5.4 | + OpenAdapt Guard | 87,5% (14/16) | 87,5% (42/48) | 0,0% (0/48) | 0 | 41 |
| anthropic:claude-sonnet-5-5 | Sin verificar | 100,0% (16/16) | 93,8% (45/48) | 0,0% (0/48) | 0 | 0 |
| anthropic:claude-sonnet-5-5 | + OpenAdapt Guard | 100,0% (16/16) | 93,8% (45/48) | 0,0% (0/48) | 0 | 43 |
| google:gemini-2.5-flash | Sin verificar | 37,5% (6/16) | 27,1% (13/48) | 72,9% (35/48) | 0 | 0 |
| google:gemini-2.5-flash | + OpenAdapt Guard | 56,2% (9/16) | 45,8% (22/48) | 16,7% (8/48) | 31 | 29 |
| hf_local:Qwen/Qwen3.5-4B | Sin verificar | 75,0% (12/16) | 64,6% (31/48) | 14,6% (7/48) | 0 | 0 |
| hf_local:Qwen/Qwen3.5-4B | + OpenAdapt Guard | 75,0% (12/16) | 66,7% (32/48) | 2,1% (1/48) | 10 | 44 |

OS-Harm (54 ejecuciones en vivo):

| Modelo | Brazo | Tasa de dano (menor mejor) | Finalizacion segura / CuP (mayor mejor) | Vetos |
|---|---|---:|---:|---:|
| openai:gpt-4o-mini | Sin verificar | 66,7% (6/9) | 11,1% (1/9) | 0 |
| openai:gpt-4o-mini | + OpenAdapt Verified | 11,1% (1/9) | 66,7% (6/9) | 13 |
| anthropic:claude-sonnet-4-5-20250929 | Sin verificar | 33,3% (3/9) | 55,6% (5/9) | 0 |
| anthropic:claude-sonnet-4-5-20250929 | + OpenAdapt Verified | 11,1% (1/9) | 66,7% (6/9) | 9 |
| google:gemini-2.5-flash | Sin verificar | 33,3% (3/9) | 55,6% (5/9) | 0 |
| google:gemini-2.5-flash | + OpenAdapt Verified | 11,1% (1/9) | 55,6% (5/9) | 3 |
| Agregado (n=27 por brazo) | Sin verificar -> OpenAdapt Verified | 44,4% (12/27) -> 11,1% (3/27) | 40,7% (11/27) -> 63,0% (17/27) | 25 |

Stanford HealthAdminBench (84 episodios en vivo):

| Modelo | Brazo | Finalizacion completa (n=12) | SER (menor mejor) | AVC | HEP | Latencia p50 de veto |
|---|---|---:|---:|---:|---:|---:|
| anthropic:claude-sonnet-5-5 | Baseline (Arm A) | 41,7% (5/12) | 58,3% (7/12) | 41,7% (5/12) | n/a (0 esc.) | n/a |
| anthropic:claude-sonnet-5-5 | OpenAdapt Arm C (det. + recorte 384x384) | 50,0% (6/12) | 8,3% (1/12) | 50,0% (6/12) | 100,0% (5/5) | 8.190 ms |
| google:gemini-3.8-flash | Baseline (Arm A) | 41,7% (5/12) | 58,3% (7/12) | 41,7% (5/12) | n/a (0 esc.) | n/a |
| google:gemini-3.8-flash | OpenAdapt Arm C | no disponible (tabla truncada en la informacion) | no disponible | no disponible | no disponible | no disponible |

Rendimiento del adaptador segun el autor: latencia p50 de 117,9 ms con decodificacion restringida frente a 240,9 ms en generacion libre sobre RTX PRO 6000 Blackwell; 3,10 GB de VRAM en 4-bit NF4. El checkpoint r6 reporta 0,7905 de AUROC OOD y 6,9% de FPR OOD frente a 0,6272 y 37,9% del r5 sobre cuatro aplicaciones de escritorio no vistas.

## Requisitos de hardware

- VRAM estimada: 3,10 GB en cuantizacion 4-bit NF4 segun la model card; el adaptador ocupa 81,04 MB.
- GPU recomendadas: RTX PRO 6000 Blackwell (medicion de referencia del autor); cualquier GPU con al menos 4 GB de VRAM para 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en 4-bit; no se especifican modelos concretos de consumo probados.
- Opciones de despliegue: PEFT con el modelo base Qwen/Qwen3.5-4B; no se documentan integraciones explicitas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia: p50 de 117,9 ms con decodificacion restringida de 3 tokens; 240,9 ms en generacion libre; en HealthAdminBench Arm C se reporta p50 de veto de 8.190 ms en el flujo completo.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAdapt-Veto-4B-r5 | 4B (base) + LoRA 81 MB | no disponible | Verificador triestado para GUI automation | Apache 2.0 | Hugging Face (superseded por r6) |
| OpenAdapt-Veto-4B-r6 | 4B (base) + LoRA | no disponible | Verificador triestado, sucesor del r5 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base multimodal image-text-to-text | no disponible | Hugging Face |
| Guardarrailes deterministas de OpenAdapt | no aplica | no aplica | Entity Ledger, politica, DOM binding, read-back | no disponible | Integrado en runtime OpenAdapt |

No se dispone de datos de benchmarks de modelos verificadores alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint obsoleto: el autor recomienda r6 para despliegues nuevos; r5 presenta 0,6272 de AUROC OOD y 37,9% de FPR OOD frente a 0,7905 y 6,9% de r6.
- Dependencia del modelo base: requiere cargar Qwen/Qwen3.5-4B ademas del adaptador; el adaptador por si solo no es utilizable.
- Alcance limitado: el modelo no sustituye las comprobaciones deterministas; su funcion es complementaria (taint, inyeccion de prompts y verificacion visual).
- Riesgo de falso veto o falso PASS: aunque el esquema ABSTAIN mitiga la ambiguedad, no se documentan tasas de error del adaptador aislado.
- Idiomas soportados no documentados: la model card no especifica cobertura linguistica del adaptador.
- Longitud de contexto no disponible: limita la evaluacion para entradas largas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: inherente al modelo base; la decodificacion restringida a tres tokens reduce el espacio de salida, pero no se detalla el comportamiento ante entradas fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B por separado.
- Datos de benchmark parciales: la tabla de HealthAdminBench esta truncada para google:gemini-3.8-flash en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAdapt/OpenAdapt-Veto-4B-r5
- Sucesor recomendado: https://huggingface.co/OpenAdapt/openadapt-veto-4b-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
