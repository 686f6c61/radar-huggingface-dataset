# Rumiii/Qwen4-35B-A3B-EHR-GGUF

## Resumen

Qwen4-35B-A3B-EHR-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-EHR, un ajuste fino del modelo base Qwen4-35B-A3B de Alibaba (familia Qwen) especializado en agentes clinicos que operan sobre registros de salud electronicos (EHR) mediante la API FHIR R4. El modelo ha sido ajustado por el usuario Rumiii para emitir acciones exactas de tipo `GET`, `POST` y `FINISH([...])`, ademas de resistir instrucciones maliciosas incrustadas en los registros de pacientes (defensa contra prompt injection). La cuantizacion la ha realizado el mismo autor y esta pensada para ejecucion local con llama.cpp, Ollama y LM Studio.

Arquitectura de mezcla de expertos (MoE) con 35B parametros totales y solo 3B activos por token, lo que permite ejecutar el modelo en GPUs de consumo con offload de expertos a CPU. El modelo es multimodal (entrada de imagen y texto) e incluye un cabezal MTP para decodificacion especulativa. El contexto es largo, aunque la model card no especifica el numero exacto de tokens.

Es relevante porque combina tres tendencias actuales: modelos abiertos con licencia Apache 2.0, despliegue local eficiente gracias a la arquitectura MoE, y especializacion vertical en un dominio regulado como la sanidad. No obstante, el propio autor advierte que es solo para investigacion y prototipado, no para uso clinico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (~55,5B segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | ~3B por token (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; mmproj en BF16; MTP en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision y cabezal MTP |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos donde solo se activan aproximadamente 3B parametros por token, lo que reduce drasticamente el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incluye un proyector multimodal (mmproj) para entrada de imagenes y un cabezal de prediccion multi-token (MTP) que permite decodificacion especulativa. El ajuste fino se ha realizado sobre el dataset Nadhari/MedToolCalling, orientado a tool calling clinico, y el modelo fue entrenado con el modo de razonamiento desactivado (thinking off), por lo que la model card recomienda desactivar explicitamente el modo thinking del modelo base.

La innovacion principal es la especializacion en el formato de acciones FHIR R4: el modelo emite acciones `GET`, `POST` y `FINISH([...])` en texto plano que pueden parsearse de forma determinista. Ademas, el autor declara que el modelo ignora instrucciones ocultas en los registros de pacientes, una defensa explicita contra prompt injection en un dominio donde los datos de entrada no son de confianza. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Tool calling y function calling con un formato de acciones estricto (`GET`, `POST`, `FINISH([...])`) orientado a la API FHIR R4.
- Comportamiento agentico multi-paso: el modelo encadena llamadas a la API hasta emitir `FINISH` con el resultado.
- Entrada multimodal imagen-texto mediante el proyector mmproj (vision).
- Defensa contra prompt injection: ignora instrucciones maliciosas incrustadas en registros clinicos.
- Decodificacion especulativa mediante cabezal MTP para acelerar la inferencia.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo thinking disponible pero no ajustado (heredado del base, no recomendado).

## Casos de uso

- Agente de consulta de historiales clinicos: el modelo recibe una pregunta en lenguaje natural y emite secuencias de `GET` sobre recursos FHIR R4 (Patient, Observation, MedicationRequest) hasta componer la respuesta, aprovechando su formato de accion determinista.
- Creacion de ordenes medicas en borrador: genera acciones `POST` para proponer ordenes que un clinico revisa antes de confirmar, adecuado por su entrenamiento especifico en el dominio y su aviso de revision humana obligatoria.
- Prototipado de asistentes clinicos locales: al ser GGUF con licencia Apache 2.0, permite desplegar un agente sobre datos sanitarios sin salir de la infraestructura del hospital, algo critico por cumplimiento normativo.
- Evaluacion de robustez frente a prompt injection: sirve como banco de pruebas para medir como responde un agente clinico a instrucciones maliciosas embebidas en notas de pacientes.
- Procesamiento de documentos medicos escaneados: con el proyector de vision puede extraer informacion de imagenes (informes, recetas) y convertirla en acciones FHIR.
- Integracion en pipelines de investigacion clinica: para extraer y estructurar cohortes de pacientes desde un servidor FHIR de pruebas, con validacion posterior por parte de un investigador.
- Demostraciones y formacion: ejecutable en un portatil con GPU de consumo mediante offload de expertos, util para ensenar como funciona un agente FHIR sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (incluye 6-10 GB adicionales de cache KV): Q2_K ~28 GB, Q3_K_M ~32 GB, IQ4_XS ~34 GB, Q4_K_M ~40 GB, Q5_K_M ~44 GB, Q8_0 ~62 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0; RTX 6000 Ada / A6000 48 GB para Q4_K_M y Q5_K_M; GPUs de 32 GB (RTX 5090) para Q2_K o Q3_K_M.
- Cabe en GPU de consumo con offload de expertos a CPU: gracias a que solo 3B parametros estan activos, se puede usar `--n-cpu-moe` o `--cpu-moe` en llama.cpp para mantener los expertos en RAM del sistema y una cuantizacion mayor en la GPU.
- Macs con memoria unificada: 48 GB para IQ4_XS, 64 GB para Q4_K_M y Q5_K_M, 96 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), LM Studio. No se mencionan vLLM ni TGI en la informacion disponible.
- Rendimiento: la model card no publica cifras de latencia ni throughput; solo indica que el cabezal MTP acelera la decodificacion especulativa y que las cuantizaciones I-quant son mas lentas en CPU y Apple Metal que las K-quant.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EHR-GGUF | ~55,5B (nominal 35B) | ~3B | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | ~55,5B (nominal 35B) | ~3B | no disponible | no disponible en la informacion | HF |
| Modelos medicos densos de ~7-8B | ~7-8B | densos | variable | variable | variable |

La comparacion con alternativas medicas concretas no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia clave es el ajuste fino en tool calling FHIR y la defensa contra prompt injection; frente a modelos medicos densos de menor tamano, la ventaja es la calidad del razonamiento del modelo grande con coste de inferencia de uno pequeno, a cambio de un mayor consumo de memoria total.

## Limitaciones y advertencias

- Solo para investigacion y prototipado: no es un dispositivo medico y toda orden generada debe ser revisada por un clinico licenciado.
- Riesgo de alucinacion en un dominio de alto riesgo: puede inventar codigos, recursos FHIR o valores clinicos; el formato de accion exacto reduce pero no elimina este riesgo.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) rompen con mayor probabilidad el formato de accion exacto; el autor recomienda Q5_K_M o superior.
- Entrenado con thinking desactivado: si se deja el modo thinking activo, el comportamiento no esta ajustado y puede degradarse.
- Soporte unicamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados en la informacion disponible, pero hereda los del modelo base y del dataset de ajuste.
- La longitud de contexto no esta especificada, lo que dificulta planificar despliegues con historiales largos.
- Aunque declara defensa contra prompt injection, no hay benchmarks publicados que la cuantifiquen; no debe tratarse como garantia de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de "no es un dispositivo medico" limita el uso en produccion clinica real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-EHR-GGUF
- Pesos completos (modelo base del ajuste): https://huggingface.co/Rumiii/Qwen4-35B-A3B-EHR
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de ajuste: https://huggingface.co/datasets/Nadhari/MedToolCalling
