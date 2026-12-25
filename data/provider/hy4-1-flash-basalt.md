# Provider/Hy4.1-flash-Basalt

## Resumen

Hy4.1-flash-Basalt es un empaquetado en un unico archivo (formato Basalt) del modelo `tencent/Hy4.1-flash` de Tencent, cuantizado a NVFP4 y Q8_0, publicado por el usuario Provider en Hugging Face. Se trata de un modelo base de tipo Mixture-of-Experts disperso con 220B parametros totales y aproximadamente 12B activos por token, que incorpora Hyper-Connections, atencion MLA (Multi-head Latent Attention), una tabla de memoria Engram de 64B parametros, contexto nativo de 1M tokens y vision nativa.

El pack pesa 146.27 GiB y esta disenado para ejecutarse con el motor Basalt, descargando los expertos enrutados desde RAM del host y la tabla Engram desde NVMe, de modo que las capas densas permanecen residentes en VRAM. El atractivo principal es que permite servir un modelo de 220B con una velocidad de decodificacion de 72-89 tok/s en una unica GPU RTX PRO 6000 Blackwell de 96 GB, gracias a que solo se leen unos 6-7 GB de pesos activos por token.

El repo se publica el 24 de diciembre de 2026, tiene 3 likes y 0 descargas en el momento de la consulta, y la licencia `tencent-hy-license` no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (MosE) con Hyper-Connections y atencion MLA; vision nativa |
| Parametros totales | 220B |
| Parametros activos | ~12B por token |
| Longitud de contexto | 1M tokens nativos (configurado con `--max-context` en Basalt) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (proyecciones densas, MLA, expertos compartidos, embeddings), F8_E4M3_RAW (tabla Engram), BF16 (proyector de vision) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | tencent-hy-license (etiqueta `other`) |
| Formato de pesos | Basalt NVFP4 (archivo unico `.basalt`, 146.27 GiB); existen repos hermanos en GGUF (MXFP4_MOE + mmproj) |
| Tamano del repo | 157.1 GB |
| Libreria | basalt |
| Modelo base | tencent/Hy4.1-flash |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformer Mixture-of-Experts de 220B/12B activos. Cada token activa una fraccion pequena de los 512 expertos enrutados por capa, con latente de 1536x1536, y las capas 1-41 contienen expertos enrutados. Sobre la潜移默a MLA estandar del transformer se anaden dos componentes propios: Hyper-Connections (conexiones densas entre capas) y una tabla Engram de 64B parametros (59.01 GiB en F8_E4M3_RAW) que se consulta como un lookup O(1) por rango desde NVMe, sin gasto de RAM.

El pack Basalt se construye directamente desde los BF16 de `tencent/Hy4.1-flash` con un unico redondeo determinista. La cuantizacion NVFP4 de los expertos reduce la huella activa a ~6-7 GB por token, explotando los Tensor Cores FP4 nativos de Blackwell. La atencion MLA mantiene un KV cache compacto, lo que permite ampliar el contexto. El paquete no incluye el drafter especulativo opcional DFly (el config del drafter de `Hy4.1-flash` es distinto al de `Hy4-flash`), pero el decodificador especulativo built-in de Basalt (sufijo/n-gram) alcanza una aceptacion del 25%-67%.

## Capacidades

- Generacion de texto, razonamiento matematico y combinatoria (prueba superada: conteo de numeros de 4 digitos estrictamente crecientes = 126).
- Programacion algorimica: genera e implementa codigo ejecutable y unit-tested (prueba superada: LRU Cache con DLL en O(1)).
- Tool calling / function calling en paralelo: dos herramientas OpenAI en un mismo turno (prueba superada, 89.4 tok/s).
- Razonamiento multi-paso y agentes: API compatible con OpenAI y Anthropic, lo que facilita integraciones con frameworks de agentes.
- Vision nativa mediante el proyector `mmproj` (BF16, 0.97 GiB), cargado con `--vision`.
- Contexto largo: recall exacto verificado en needle-in-a-haystack de 5.2K tokens; contexto nativo de 1M.
- Multilingue: no hay lista de idiomas en la informacion disponible.
- Modo de razonamiento think: no disponible en la informacion suministrada.
- Generacion de prosa larga sostenida (1.024 tokens sin degradacion).
- Roleplay narrativo sin rechazos en la prueba de fantasia oscura (repos hermanos "Uncensored/Abliterated" disponibles aparte).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a MLA, con coste de KV cache reducido.
- Generacion de codigo en produccion: soporte de tool calling en paralelo y APIs compatibles con OpenAI y Anthropic, integrable en pipelines CI/CD mediante un endpoint local `http://127.0.0.1:8080/v1`.
- Agentes autonomos multi-paso: la epsilon combinacion de tool calling paralelo y contexto extenso permite mantener estado de herramienta y memoria entre pasos.
- Analisis de documentos extensos y archivos tecnicos: needle-in-a-haystack verificado en 5.2K tokens; el contexto nativo de 1M lo hace apto para archivadores largos.
- Despliegue on-premise de un 220B en una unica GPU Blackwell: 146 GiB en NVMe + 78 GiB de expertos en RAM + 6.6 GiB de capas densas en VRAM, con 72-89 tok/s.
- Altas tasas de generacion en aplicaciones interactivas: >= 25% de aceptacion en decodificacion especulativa built-in reduces la latencia percibida.
- Investigacion en cuantizacion NVFP4: el pack esta construido de forma determinista desde BF16 con un solo redondeo, util como referencia reproducible.
- Prototipado multimodal: vision nativa via `mmproj` (0.97 GiB) permite tareas de imagen-texto sin un segundo modelo.

## Benchmarks y rendimiento

Datos de la model card (ademas de resultados de capacidad, no benchmarks academicos tipo MMLU):

| Prueba | Resultado | Prefill | Decodificacion | TTFT | Cache expertos |
|---|---|---|---|---|---|
| Combinatoria (4 digitos crecientes = 126) | PASS | 59t / 0.3s | 80.3 tok/s (451t) | 0.4s | 100% hit / 0% PCIe |
| Codigo algoritmico (LRU Cache O(1)) | PASS | 86t / 0.2s | 83.3 tok/s (1.428t) | 0.2s | 100% hit / 0% PCIe |
| Tool calling paralelo (2 herramientas) | PASS | 299t / 0.6s | 89.4 tok/s (176t) | 0.6s | 100% hit / 0% PCIe |
| Needle-in-a-haystack (5.2K) | PASS | 755 tok/s (5.206t / 6.9s) | 25.7 tok/s (288t) | 7.4s | 100% hit / 0% PCIe |
| Prosa larga sostenida (1.024 tokens) | Clean | 70t / 0.2s | 78.6 tok/s (1.024t) | 0.2s | 100% hit / 0% PCIe |
| Roleplay fantasia oscura (512t) | Clean | 69t / 0.1s | 80.6 tok/s (512t) | 0.1s | 100% hit / 0% PCIe |

- 6/6 pruebas de capacidad y tool calling superadas sin artefactos atribuibles a la cuantizacion.
- Decodificacion en contexto corto: 71,6-89,4 tok/s sostenidos, TTFT 0,1-0,6s.
- Prefill de 5.2K tokens: 755 tok/s.
- Carga en frio: 24,6s (cuda0=6,6 GiB, ram=78,2 GiB).
- No hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 6.6 GiB para capas densas residentes, mas cache de expertos en VRAM (los expertos "hot" se mantienen en VRAM); el pool completo de 78.2 GiB NVFP4 de expertos vive en RAM del host.
- RAM del host: ~78.2 GiB para los expertos enrutados.
- Almacenamiento NVMe: 59.01 GiB para la tabla Engram (streaming desde disco) y el archivo del pack de 146.27 GiB.
- GPU recomendada: RTX PRO 6000 Blackwell de 96 GB (configuracion probada). Requiere hardware Blackwell con Tensor Cores FP4 para la velocidad NVFP4 nativa.
- Consumer GPU: no hay datos de ejecucion en RTX 4090 u otras consumer en la informacion disponible. Dada la dependencia de FP4 nativo y la RAM requerida, es poco probable sin adaptaciones.
- Motores de despliegue: `basalt serve` (servidor openAI/Anthropic-compatible con UI web y telemetria). Existe variante GGUF (MXFP4_MOE + mmproj) para llama.cpp/Ollama, pero no se reportan metricas en esa variante.
- Latencia y throughput: TTFT 0,1-0,6s en contexto corto; 71,6-89,4 tok/s de decodificacion; 755 tok/s de prefill en 5.2K.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables directos en la informacion suministrada (mismo tamano o misma tarea). La model card solo enlaza variantes del mismo modelo base: `tencent/Hy4.1-flash` (BF16), `Provider/Hy4.1-flash-GGUF`, `Provider/Hy4.1-flash-Uncensored-Basalt` y `Provider/Hy4.1-flash-Uncensored-GGUF`.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Hy4.1-flash-Basalt (NVFP4) | 220B / ~12B activos | 1M | Basalt NVFP4 | tencent-hy-license |
| Hy4.1-flash (BF16) | 220B / ~12B activos | 1M | safetensors (BF16) | tencent-hy-license |
| Hy4.1-flash-GGUF | 220B / ~12B activos | 1M | GGUF (MXFP4_MOE) | tencent-hy-license |
| Hy4.1-flash-Uncensored-GGUF | 220B / ~12B activos | 1M | GGUF (MXFP4_MOE) | tencent-hy-license |

## Limitaciones y advertencias

- La licencia `tencent-hy-license` es "other" y no se reproduce su texto en la informacion disponible; antes de uso comercial hay que revisar el archivo LICENSE del repo base.
- Requiere hardware Blackwell con soporte NVFP4 para velocidades nativas; fuera de eso, el rendimiento puede caer drasticamente.
- Dependencia de NVMe para la tabla Engram: un almacenamiento lento degrada el throughput.
- Riesgo de alucinacion no evaluado en la informacion suministrada; el modelo es base/finetune de Tencent y no se documenta el alineamiento.
- No se enumeran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- El paquete no incluye el drafter DFly; la aceptacion especulativa del 25%-67% es una horquilla, no un minimo garantizado.
- El repo tiene 0 descargas y 3 likes en la fecha de consulta; el ecosistema de terceros alrededor de este pack es muy incipiente.
- El checkpoint base es `tencent/Hy4.1-flash`, no la variante "uncensored"; behaviours como rechazos dependen del base y del prompt, no del pack.
- La cuantizacion NVFP4 de expertos introducir puede degradar tareas sensibles a precision; solo se verificaron 6 pruebas concretas.

## Enlaces

- Repo principal: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repo hermano uncensored Basalt NVFP4: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- Repo hermano GGUF: https://huggingface.co/Provider/Hy4.1-flash-GGUF
- Repo hermano uncensored GGUF: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF

(Los resultados de busqueda web suministrados corresponden a definiciones genericas de la palabra "provider" y no son enlaces relevantes al modelo.)
