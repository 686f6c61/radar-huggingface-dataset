# openamer-max/openamer-max-pro-adapter

## Resumen

OpenAmer-Max-pro es un adaptador LoRA (PEFT) desarrollado por Amer Sacirovic bajo el perfil openamer-max, concebido para el escalon "pro" (24B) de la familia OpenAmer-Max. Se entrena sobre el modelo base mistralai/Mistral-Small-24B-Instruct-2501 y no es directamente ejecutable: debe fusionarse con la base mediante `merge_and_unload()` y, para su despliegue, convertirse a GGUF (f16 y posterior cuantizacion con `llama-quantize`). El repositorio ocupa 0,8 GB y contiene unicamente los pesos del adaptador en safetensors.

El objetivo declarado es alimentar el asistente local-first OpenAmer para Windows, un paquete que integra 126 herramientas, interfaz de escritorio, entrada por voz y control del navegador, y que funciona sin cloud ni API key usando Ollama con este modelo. El adaptador esta orientado a los idiomas aleman (de) y bosnio (bs), aunque el modelo base aporta cobertura multilingue adicional.

La relevancia actual del proyecto reside en su enfoque de despliegue totalmente local sobre hardware de consumo: la version ya convertida se publica como Q4_K_M de 13,4 GB en el repositorio openamer-max-pro. La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales por parte del autor del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral-Small-24B-Instruct-2501 |
| Parametros totales | no disponible (adaptador de 0,8 GB; la base Mistral-Small-24B tiene 24B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado (13,4 GB); f16 para la conversion intermedia |
| Idiomas soportados | aleman (de), bosnio (bs); el proyecto declara 185 idiomas para la familia, no verificado para este adaptador |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio del modelo fusionado |
| Rango LoRA | 32 |
| Alpha LoRA | 64 |
| Modulos objetivo | up_proj, q_proj, down_proj, gate_proj, k_proj, o_proj, v_proj |
| Modelo base | mistralai/Mistral-Small-24B-Instruct-2501 |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation con rango 32 y alpha 64, aplicada sobre las proyecciones de atencion y de la MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj) del transformer Mistral-Small-24B-Instruct-2501. Al cubrir tanto atencion como capas feed-forward, el ajuste afecta a un espectro amplio de representaciones internas, no solo a la atencion, lo que es coherente con un objetivo de especializacion en dominio (asistente de escritorio con herramientas) mas que de simple estilo.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica metrica de evaluacion publicada es un conjunto congelado de 45 casos de preguntas de producto, con 43/45 aciertos (95,6 %), disponible como dataset openamer-max-benchmark y con scripts en el repositorio GitHub openamer-max/models. No hay detalle sobre la innovacion tecnica del adaptador mas alla de la configuracion LoRA descrita.

## Capacidades

- Generacion de texto conversacional en aleman y bosnio, orientada a un asistente de escritorio.
- Integracion con un ecosistema de 126 herramientas declarado por el proyecto OpenAmer (function calling a nivel de aplicacion, no verificado en el adaptador).
- Uso como motor local de un asistente con control de navegador y entrada por voz, mediante la aplicacion OpenAmer para Windows.
- Capacidades multilingues heredadas del modelo base Mistral-Small-24B-Instruct-2501 (no verificadas especificamente para el adaptador).
- Razonamiento y codigo: presumiblemente heredados de la base, sin datos especificos publicados para el adaptador.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio local en aleman: el adaptador, fusionado con Mistral-Small-24B y cuantizado a Q4_K_M, alimenta la aplicacion OpenAmer con 126 herramientas sin conexion a cloud, lo que encaja en entornos con requisitos de privacidad o sin acceso a API externas.
- Atencion al cliente en bosnio: el ajuste especifico en bs permite conversaciones multi-turno en ese idioma sobre el modelo base; util para empresas con clientela en Bosnia y Herzegovina que quieran desplegar on-premise.
- Preguntas sobre catalogo de productos: el benchmark publicado (45 casos de preguntas de producto, 95,6 % de aciertos) sugiere uso en asistentes de preventa o soporte de producto donde el dominio este acotado.
- Despliegue en hardware de consumo: la version Q4_K_M de 13,4 GB permite ejecucion en GPUs de 16 GB o superiores, habilitando prototipos locales sin infraestructura dedicada.
- Base para fine-tuning adicional: al ser un adaptador LoRA sobre una base Apache-2.0, sirve como punto de partida para especializaciones posteriores en otros dominios o idiomas manteniendo el coste de entrenamiento bajo.
- Integracion en pipelines de agentes con Ollama: el modelo convertido a GGUF puede servirse con Ollama y combinarse con herramientas externas, lo que facilita prototipos de agentes multi-paso en local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Preguntas de producto, conjunto congelado de 45 casos | 43/45 (95,6 %) | Dataset publico openamer-max-benchmark; scripts en GitHub openamer-max/models |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la version Q4_K_M ocupa 13,4 GB en disco, por lo que se recomienda al menos 16 GB de VRAM para cargar el modelo completo en GPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB, al limite), A100 40/80 GB, H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 4060 Ti de 16 GB) usando Q4_K_M; con cuantizaciones menores no documentadas podria reducirse el requisito.
- Opciones de despliegue: Ollama (mencionado explicitamente por el autor), llama.cpp y `llama-quantize` para la conversion; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenAmer-Max-pro (adaptador) | LoRA sobre 24B | no disponible | Apache-2.0 | Hugging Face; GGUF Q4_K_M publicado | Especializado en de/bs, asistente local |
| mistralai/Mistral-Small-24B-Instruct-2501 | 24B | no disponible en la informacion | Apache-2.0 | Hugging Face | Modelo base sin especializacion |
| Alternativas de 24B con adaptadores LoRA comunitarios | 24B | variable | variable | Hugging Face | No se dispone de comparativa concreta en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- El adaptador no es directamente ejecutable: requiere fusion con la base y conversion a GGUF para su despliegue, lo que anade pasos y posibles errores de configuracion.
- El unico benchmark publicado es un conjunto de 45 casos de preguntas de producto; su tamano es reducido y no cubre razonamiento general, codigo ni matematicas.
- No se documentan sesgos conocidos, riesgo de alucinacion ni evaluaciones de robustez; al ser un ajuste de dominio, el riesgo de sobreajuste al estilo del dataset de entrenamiento es plausible.
- La cobertura linguistica declarada (aleman y bosnio) es limitada; el rendimiento en otros idiomas depende del modelo base y no esta verificado para el adaptador.
- La licencia Apache-2.0 permite uso comercial, pero el autor del adaptador no ofrece garantias ni soporte; el proyecto se financia mediante donaciones y patrocinio.
- El ecosistema OpenAmer (aplicacion Windows, 126 herramientas) es un componente separado del adaptador; su calidad y seguridad no se evaluan en esta ficha.
- La fecha de creacion del repositorio (2026-11-12) y la del instalador (v261127) son posteriores a la fecha de esta ficha; verificar su vigencia antes de desplegar.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/openamer-max/openamer-max-pro-adapter
- Modelo fusionado en GGUF Q4_K_M: https://huggingface.co/openamer-max/openamer-max-pro
- Dataset de benchmark: https://huggingface.co/datasets/openamer-max/openamer-max-benchmark
- Scripts de evaluacion: https://github.com/openamer-max/models
- Instalador de OpenAmer para Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Pagina de donaciones (PayPal): https://www.paypal.com/qrcodes/p2pqrc/BVZD4HRJ9G6YG
- Grupo de soporte en Facebook: https://www.facebook.com/groups/1862788325147358/
