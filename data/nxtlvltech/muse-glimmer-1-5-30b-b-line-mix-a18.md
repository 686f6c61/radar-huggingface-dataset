# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18

## Resumen

Muse-Glimmer-1.5-30B-B-Line-Mix-A18 es una cuantizacion de precision mixta del modelo base `meta-models/Muse-Glimmer-1.5-30B` (Meta Superintelligence Labs), publicada por el usuario `nxtlvltech` bajo licencia Apache-2.0. El pack ocupa 18,157 GB con un promedio efectivo de 5,215 bits por peso y esta optimizado para ejecutarse en GPUs Intel Arc Pro B70 mediante el runtime B-Line, un fork modificado de Xenithium.

Se trata de una cuantizacion con imatrix de cinco dominios (codigo, matematicas, chat, prosa y tool calling) y precision mixta consciente de componentes: embeddings, `lm_head` y atencion en Q8_0/Q6_K, capas MLP/FFN en Q5_K/Q4_K/int4_asym_g32 y layer norms en BF16 exacto. El modelo base es un transformer de 30B con vision integrada (torre ViT-G/14 de 50 capas, disponible como pack separado) y ventana de contexto de al menos 128K tokens segun los datos de KV cache del pack.

Su relevancia radica en que ofrece un equilibrio entre calidad (KL de 0,00823 frente a BF16, con top-1 del 96,0 %) y tamano reducido, con verificacion SHA-256 de 418 modulos y cadena de hash de decodificacion completa, lo que facilita su despliegue en hardware Intel Arc con requisitos de VRAM moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (39 capas sliding + 13 capas globales), torre de vision ViT-G/14 de 50 capas (pack separado) |
| Parametros totales | 30B (modelo base); no disponible el desglose exacto del pack cuantizado |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens en el ejemplo de arranque; KV cache documentada para 128K y 1M tokens |
| Tipos de cuantizacion | Q4_K (156 tensores), Q6_K (260 tensores), Q8_0 (2 tensores); precision mixta con imatrix; 5,215 bits/peso efectivos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack propietario B-Line/Xenithium (tensores Q4_K, Q6_K, Q8_0); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B emplea una arquitectura transformer con atencion hibrida que combina 39 capas de atencion sliding y 13 capas de atencion global, lo que permite gestionar contextos largos con un coste de KV cache reducido (aproximadamente 965 MB por usuario a 128K con KV int8, o 526 MB con KV int4). Incluye una torre de vision ViT-G/14 de 50 capas distribuida como pack independiente (`Vision-Q8`, 2,05 GB).

El proceso de cuantizacion de este pack (Plan A) se realizo con la herramienta `bline-quant` usando exclusivamente datos publicos de calibracion: una imatrix de cinco dominios con 80 x 512 = 40.960 tokens repartidos entre codigo, matematicas, chat, prosa y tool calling. La precision mixta es consciente de componentes: embeddings, `lm_head` y atencion se mantienen en Q8_0/Q6_K, las capas MLP/FFN usan Q5_K/Q4_K/int4_asym_g32 ponderados por imatrix, y todas las layer norms permanecen en BF16 exacto. Cada shard cuantizado se verifica con SHA-256 y se redecuantiza desde disco antes de generar `SHA256SUMS`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contextos largos (hasta 128K e incluso 1M tokens segun la documentacion de KV cache).
- Capacidades de vision: la torre ViT-G/14 (pack `Vision-Q8`) alcanza 22/22 (100 %) en preguntas visuales de Q&A con 64 ms de latencia GPU o 0 GB de VRAM en modo CPU, sin penalizacion en la decodificacion de texto.
- Soporte de tool calling y function calling, reflejado en el dominio de calibracion de la imatrix.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante el drafter Muse DBlaze (`DBlaze-P7`, 5,20 GB), con DFlash-2 y arboles de hasta 24 filas.
- Modo de copia sin perdida (`--copy-lookup 1`) para edicion de codigo, con hasta 1.781 tok/s y 33,2 tok/paso.
- Servidor HTTP compatible con streaming SSE de OpenAI y modo multiusuario (`--slots 8`).
- No se mencionan etiquetas think ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contextos de 128K tokens usando solo 965 MB de KV cache (int8) o 526 MB (int4) por usuario, lo que permite atender a 8 usuarios simultaneos con 1M de contexto en 48,4 GiB en dos GPUs B70.
- Generacion y edicion de codigo en produccion: el modo `--copy-lookup 1` alcanza 1.165-1.781 tok/s con 0,00 GiB de VRAM adicional y sin perdida en matematicas o chat, adecuado para tareas de refactorizacion y edicion asistida.
- Asistente multimodal con preguntas sobre imagenes: la torre de vision responde con 100 % de acierto (22/22) en Q&A visual con 64 ms de latencia, sin afectar al rendimiento de decodificacion de texto.
- Despliegue de bajo coste en hardware Intel Arc: el pack de 18,157 GB cabe en GPUs Arc Pro B70 y B60, con 697,6 tok/s de prefill a 4K y 12,9-13,5 tok/s de decodificacion en modo plano.
- Servicio de inferencia de alto rendimiento con decodificacion especulativa: con Muse DBlaze se alcanzan 164,7-200,2 tok/s en una B70, 243,6-298,9 tok/s en dos y 317,9-399,4 tok/s en cuatro, con streaming SSE compatible con OpenAI.
- Procesamiento de documentos largos y needle-in-a-haystack: el KV cache int4 mantiene paridad 4/4 en pruebas de needle y 20/20 en GSM8K frente a int8, con 3,69 GiB por usuario a 1M de contexto.
- Agentes con tool calling en pipelines automatizados: el dominio de tool calling presente en la imatrix de calibracion y el soporte de function calling lo hacen adecuado para flujos de agente multi-paso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL vs Q8_0 (87-ctx / 696-pos) | 0,00822 (-37 % frente a B70-Auto17G 0,0130; -54 % frente a B70-Pro 0,0178) |
| KL vs BF16 | 0,00823 (top-1 96,0 %, greedy 10/10, exact-48 30 %) |
| Weight SQNR vs BF16 | 33,94 dB (ponderado por imatrix: 34,98 dB) |
| Prefill 4K, 1x Intel Arc Pro B70 | 697,6 tok/s (0 fallos) |
| Decode plano / DFlash-2 D7, 1x B70 | 12,9-13,5 / 32,2 tok/s (6,30 tok/paso) |
| GSM8K, B-Line + DBlaze `tw15` K=15 (temp=1,0) | 164,7 / 243,6 / 317,9 tok/s (1x / 2x / 4x B70) |
| GSM8K, B-Line + DBlaze `tw23` (temp=1,0) | 170,3 / 249,1 / 302,4 tok/s |
| HTTP server greedy | 193,9-200,2 / 294,8-298,9 / 399,4 tok/s |
| Direct CLI 256 tok greedy | 385,3 (pico 524) / 471,9 (pico 683) tok/s en 2x / 4x |
| Multiusuario `--slots 8` (temp=1,0) | 507,8 (8K) / 323,1 (128K) tok/s en 2x; 277,4 agregado en 4x |
| Copy lookup | 1.165 / 1.781 tok/s (temp=1,0 / 0,0), 33,2 tok/paso |
| Vision Q&A | 22/22 (100 %), 64 ms, 0,0 % de caida en decode de texto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; los datos anteriores corresponden a metricas de cuantizacion y de rendimiento del runtime B-Line.

## Requisitos de hardware

- VRAM estimada: el pack pesa 18,157 GB; con KV cache int8 a 128K se anaden aproximadamente 965 MB por usuario, y con int4 unos 526 MB (3,69 GiB por usuario a 1M de contexto).
- GPU recomendadas: Intel Arc Pro B70 (objetivo principal, con 1, 2 o 4 unidades); el pack `IQ4-XS` de 14,83 GB esta pensado para Arc Pro B60 de 24 GB.
- Cabe en GPU de consumo: no se confirma compatibilidad con GPUs consumer; el runtime B-Line/Xenithium esta orientado a Intel Arc con rutas XMX y oneDNN INT8xINT4.
- Opciones de despliegue: motor `xenithium-muse-engine` (B-Line v1.4.0-rc1, fork de Xenithium), servidor HTTP con streaming SSE compatible con OpenAI y modo multiusuario con slots; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 697,6 tok/s a 4K; decode 12,9-13,5 tok/s en plano y hasta 399,4 tok/s con decodificacion especulativa en 4x B70; vision 64 ms por consulta.
- Almacenamiento: 18,2 GB para el pack principal, mas 2,05 GB del pack de vision y 5,20 GB del drafter DBlaze si se usa decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | KL vs BF16 | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Mix-A18 (este pack) | 18,19 GB | Q8_0/Q6_K/Q4_K (5,215 bits/peso) | 0,00823 | Apache-2.0 | Intel Arc Pro B70 |
| Mix-B22 | 21,85 GB | Q8_0/Q5_K | 0,00189 | Apache-2.0 | Intel Arc Pro B70 |
| W4-g32 | 16,13 GB | Grupo-32 4 bits | No disponible | Apache-2.0 | Intel Arc Pro B70 (base para overlay XMX QAT) |
| IQ4-XS | 14,83 GB | 4 bits ajustado | No disponible | Apache-2.0 | Intel Arc Pro B60 (24 GB) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion; el pack reporta un top-1 del 96,0 % y un 30 % de exactitud en exact-48 frente a BF16, lo que implica cierta deriva respecto al modelo original.
- Limitaciones de contexto o idioma: el ejemplo de arranque fija 32.768 tokens; los datos de 128K y 1M dependen de configuracion de KV cache y del runtime. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime B-Line/Xenithium.
- Dependencia de hardware y runtime: el pack esta optimizado para Intel Arc Pro B70 con B-Line; no se garantiza su funcionamiento en otras GPUs ni con otros motores de inferencia.
- Verificacion: el repositorio incluye `SHA256SUMS`; se recomienda ejecutar `sha256sum -c SHA256SUMS` antes de usar los pesos.
- Metricas de rendimiento: los datos de throughput corresponden a configuraciones especificas (temp, top-p, top-k, slots, KV int8/int4) y no son directamente extrapolables a otros entornos.
- Adopcion limitada: 49 descargas y 0 likes en el momento de la consulta; el proyecto es reciente y de un autor individual.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Pack Mix-B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Pack W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Pack IQ4-XS: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Pack Vision-Q8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8
- Drafter DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Runtime B-Line v1.4.0-rc1: https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.0-rc1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
