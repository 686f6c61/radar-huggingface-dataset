# smolnikov/Ameli-2B-GGUF

## Resumen

Ameli-2B v0.7-mobile es un modelo de lenguaje multimodal y agentico de 1.942 millones de parametros desarrollado por Kirill Smolnikov (CapyAgent, Kazan), disenado especificamente para ejecucion en dispositivos moviles (iOS y Android), portatiles con 6-8 GB de RAM y CPU de gama baja. El modelo esta optimizado para el idioma ruso (con soporte secundario de ingles) y se distribuye unicamente en formato GGUF cuantizado para llama.cpp, con un peso que va desde 1,27 GB en IQ4_XS hasta 2,08 GB en Q8_0.

La propuesta de valor del modelo es la combinacion de capacidades agenticas (tool calling, recuperacion de errores, ejecucion en sandbox), vision multimodal y decodificacion especulativa nativa (Native MTP) en un paquete de menos de 1,7 GB cuando se incluye el proyector visual cuantizado. Esto lo posiciona como una opcion practica para asistentes locales en movil sin depender de la nube, manteniendo la licencia permisiva Apache-2.0.

La version v0.7-mobile introduce un ajuste por RL consciente de la longitud (grpo_v33_mobile_edge, con longitud de referencia inferior a 320 tokens) que evita razonamientos excesivamente largos en CPU moviles, ademas de una calibracion imatrix v7 especifica para trazas de tool calling en ruso. El modelo se publica con fecha de creacion el 28 de noviembre de 2026 y actualizacion el 5 de diciembre de 2026, con 655 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa Native MTP; detalles de capas y atencion no disponibles |
| Parametros totales | 1.942.653.248 (1,94 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens recomendado en 6 GB RAM; 8.192 tokens recomendado en 8-12 GB RAM |
| Tipos de cuantizacion | IQ4_XS, Q4_0, Q4_K_M, Q8_0; proyector visual en Q8_0 y BF16 |
| Idiomas soportados | Ruso (principal), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de 1,94 B de parametros con un proyector visual separado (mmproj) que se carga de forma opcional junto al modelo base en llama.cpp. Incorpora 15 tensores nativos de Native MTP (Multi-Token Prediction) que permiten decodificacion especulativa mediante `--spec-type draft-mtp`, acelerando la generacion en CPU. La atencion puede ejecutarse con Flash Attention y cache KV cuantizada en Q8_0, lo que reduce el uso de RAM aproximadamente a la mitad.

El entrenamiento incluye una fase de RL con GRPO (variante grpo_v33_mobile_edge) que penaliza respuestas largas y limita la longitud de referencia a 320 tokens, con el objetivo de producir razonamientos concisos y evitar que el modelo se quede generando indefinidamente en CPU moviles. La calibracion de cuantizacion usa imatrix v7 con 164 bloques y 152 trazas reales de tool calling, aplicando un perfil de proteccion de capas sensibles (`--quant-profile mobile`). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con calibracion especifica para el idioma ruso.
- Tool calling y function calling: el modelo esta entrenado con trazas reales de tool calls y obtiene puntuaciones altas en seleccion de herramienta (tool_select 84% en Q4_0).
- Razonamiento agentico multi-paso con recuperacion de errores (error_recovery 80% en IQ4_XS) y ejecucion en sandbox (sandbox_exec 75%).
- Vision multimodal: procesamiento de imagenes y capturas de pantalla mediante el proyector mmproj (pipeline image-text-to-text), con 5/5 en la prueba de vision reportada por el autor.
- Modo de razonamiento con etiquetas think, configurable mediante `--reasoning-format deepseek`; puede desactivarse con `--reasoning-budget 0`.
- Decodificacion especulativa nativa (Native MTP) para acelerar la inferencia en CPU.
- Optimizado para ejecucion on-device en moviles y portatiles de gama baja.

## Casos de uso

- Asistente personal local en movil: el modelo se ejecuta en PocketPal AI o ChatterUI con el cuantizado IQ4_XS (1,27 GB), permitiendo conversaciones multi-turno sin conexion en telefonos con 6 GB de RAM.
- Automatizacion de tareas con tool calling en el dispositivo: la puntuacion del 84% en tool_select y el 80% en error_recovery lo hacen adecuado para agentes que invocan APIs locales (calendario, contactos, ajustes del sistema) en apps moviles.
- Procesamiento de capturas de pantalla y fotos: con el proyector mmproj Q8_0 (365 MB) el modelo puede describir imagenes o extraer informacion de capturas, util para accesibilidad o digitalizacion de documentos en el telefono.
- Atencion al cliente en ruso con despliegue ligero: al ser un modelo de 1,94 B con licencia Apache-2.0, puede alojarse en un servidor modesto o en un portatil para gestionar conversaciones en ruso con contexto de 8.192 tokens.
- Agente de automatizacion en sandbox para entornos educativos o de prototipado: la capacidad de sandbox_exec (75%) permite ejecutar comandos controlados en un entorno aislado, adecuado para demos de agentes en hardware de bajo coste.
- Asistente de desarrollo en portatiles de 6-8 GB: integrado en llama-server con Flash Attention y KV en Q8_0, puede asistir en tareas de codigo y consultas tecnicas en ruso sin GPU dedicada.
- Prototipado rapido de pipelines agenticos: el soporte de Native MTP y la compatibilidad con endpoints de llama.cpp facilitan la integracion en pruebas de concepto antes de migrar a modelos mayores.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a pruebas internas (Agent80, Identity, Vision) ejecutadas con llama-server, no a benchmarks academicos estandar.

| Prueba | IQ4_XS | Q4_0 | Q4_K_M | Q8_0 |
|---|---|---|---|---|
| Agent80 (live) | 59/80 (73,8%) | 57/80 (71,2%) | 57/80 (71,2%) | referencia sin perdida |
| Identity | 20/20 | 20/20 | 20/20 | 20/20 |
| error_recovery | 80% | no disponible | no disponible | no disponible |
| sandbox_exec | 75% | no disponible | no disponible | no disponible |
| tool_select | no disponible | 84% | no disponible | no disponible |
| Vision + MTP | 5/5 (con mmproj Q8_0) | no disponible | no disponible | 5/5 |
| Tatenergo | no disponible | no disponible | 12/16 (hitl=0) | no disponible |

Rendimiento de velocidad reportado: 149,1 tok/s en GPU L4 con el cuantizado Q4_0 en configuracion ARM-fast. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,27 GB para IQ4_XS y Q4_0; 1,35 GB para Q4_K_M; 2,08 GB para Q8_0; anadir 365 MB (mmproj Q8_0) o 671 MB (mmproj BF16) si se usa vision.
- Moviles: telefonos con 6 GB de RAM o superior (contexto 4.096); 8-12 GB de RAM para contexto 8.192. Compatible con iOS y Android mediante PocketPal AI o ChatterUI.
- Portatiles: equipos con 6-8 GB de RAM; el conjunto completo con vision ocupa aproximadamente 1,63 GB.
- GPU recomendadas: no se especifican requisitos de GPU dedicada; el modelo esta optimizado para CPU. Se reporta 149,1 tok/s en una NVIDIA L4 con Q4_0.
- Aceleracion ARM: Q4_0 aprovecha las extensiones i8mm y dotprod en iPhone, Android Snapdragon y Apple Silicon M1-M4.
- Despliegue: llama.cpp (llama-server), PocketPal AI, ChatterUI; compatible con endpoints de llama.cpp.
- Configuracion recomendada: Flash Attention activado, cache KV en Q8_0, temperatura 0,6, top-p 0,95, `--spec-type draft-mtp --spec-draft-n-max 3`.
- Latencia y throughput: 149,1 tok/s en L4 con Q4_0; no se publican cifras para moviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Ameli-2B v0.7-mobile | 1,94 B | 4.096-8.192 | ru, en | Apache-2.0 | GGUF | Multimodal agentico movil |
| Qwen2-VL-2B | 2 B | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF | Vision-language general |
| Gemma 2 2B | 2,6 B | 8.192 | multilingue | Gemma license | safetensors, GGUF | Texto general |
| SmolVLM-2B | 2,25 B | 8.192 | en | Apache-2.0 | safetensors, GGUF | Vision-language ligero |

La comparativa se basa en caracteristicas publicas de categoria; no se dispone de resultados de benchmarks cruzados en la informacion proporcionada. Ameli-2B se diferencia por su calibracion especifica para ruso y tool calling, mientras que alternativas como Qwen2-VL-2B ofrecen mayor contexto y soporte multilingue mas amplio.

## Limitaciones y advertencias

- El modelo esta fuertemente orientado al ruso; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- El contexto maximo practico es de 8.192 tokens segun la configuracion recomendada; no se documenta soporte para ventanas mayores.
- Los benchmarks publicados (Agent80, Identity, Vision) son pruebas internas del autor, no evaluaciones academicas independientes, por lo que deben interpretarse con cautela.
- Riesgo de alucinacion inherente a un modelo de 1,94 B de parametros; no se documentan medidas especificas de mitigacion.
- El razonamiento puede degradarse en tareas complejas de multiples pasos dada la limitacion de longitud de referencia (320 tokens) impuesta por el RL.
- No se documentan sesgos especificos, pero el entrenamiento centrado en ruso puede introducir sesgos culturales y linguisticos.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Solo se distribuye en GGUF; no hay pesos en safetensors para fine-tuning directo.
- El modelo depende de funcionalidades especificas de llama.cpp (Native MTP, imatrix) que pueden no estar soportadas en otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-2B-GGUF
- Hub de la linea Ameli: https://huggingface.co/smolnikov/ameli
- Sitio del autor y benchmarks: https://smolnikovresearch.ru/models/ameli/
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
