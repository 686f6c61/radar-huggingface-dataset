# Provider/Hy4.1-flash-Basalt

## Resumen

Hy4.1-flash-Basalt es un empaquetado en un unico archivo (formato Basalt, `Hy4.1-flash-NVFP4.basalt`, 146,27 GiB) del modelo `tencent/Hy4.1-flash`, publicado por la cuenta Provider el 24 de diciembre de 2026. Se trata de un MoE disperso de 220B parametros totales y unos 12B activos por token, con arquitectura Hyper-Connections, atencion MLA, una tabla de memoria Engram de 64B parametros, contexto nativo de 1M tokens y vision nativa. El empaquetado aplica cuantizacion NVFP4 a los expertos enrutados y Q8_0 a las capas densas, pensado para servir el modelo en hardware Blackwell (FP4 nativo) con descarga de expertos desde RAM del host y streaming de la tabla Engram desde NVMe.

Su relevancia practica radica en que permite ejecutar un modelo de 220B en una unica GPU RTX PRO 6000 Blackwell de 96 GB a 72-89 tok/s sin decodificacion especulativa, y hasta 154-169 tok/s con el drafter DFly2.1, con una huella de VRAM minima de unos 7 GiB mas unos 80 GiB de RAM del sistema. El repositorio incluye variantes hermanas GGUF (con `mmproj` para vision) y versiones sin censura (abliterated), tanto en Basalt NVFP4 como en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (transformer) con Hyper-Connections, atencion MLA y tabla de memoria Engram; multimodal con proyector de vision |
| Parametros totales | 220B (incluye tabla Engram de 64B) |
| Parametros activos | ~12B por token |
| Longitud de contexto | 1M tokens nativos; probado a 8K, 64K, 128K+ y 24K (prefill a 4.552 tok/s con `--vram-reserve-mib 12288`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (proyecciones densas, MLA, expertos compartidos, embeddings), F8_E4M3_RAW (tabla Engram), BF16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiqueta `other`) |
| Formato de pesos | Basalt single-file (`.basalt`); variantes GGUF (`MXFP4_MOE` + `mmproj`) en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 220B parametros totales con unos 12B activos por token. Cada capa enruta hacia 512 expertos (dimension latente 1536×1536) en las capas 1 a 41. Incorpora Hyper-Connections, atencion MLA (cache KV compacta, lo que facilita extender el contexto), una tabla de memoria Engram de 64B parametros para recuperacion de n-gramas en `O(1)` y vision nativa mediante un proyector `mmproj` de 0,97 GiB en BF16.

El empaquetado Basalt se genero directamente desde los pesos BF16 de `tencent/Hy4.1-flash` con redondeo unico y determinista: expertos enrutados en NVFP4 (77,84 GiB), capas densas y embeddings en Q8_0 (7,45 GiB, de los cuales 6,6 GiB quedan residentes en VRAM) y tabla Engram en F8_E4M3_RAW (59,01 GiB, servida por streaming desde NVMe sin ocupar RAM). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en contexto largo: verificada con needle-in-a-haystack de 5.206 tokens con recuperacion exacta en mitad de un archivo.
- Razonamiento matematico: supera comprobaciones de combinatoria (calculo de numeros de 4 digitos estrictamente crecientes igual a 126).
- Codigo: genera implementaciones algoritmicas ejecutables y verificadas mediante tests unitarios (cache LRU con lista doblemente enlazada en O(1)).
- Tool calling / function calling: soporta llamadas paralelas a multiples herramientas OpenAI en un mismo turno (verificado con 2 herramientas).
- Vision nativa: mediante el proyector `mmproj` incluido, activable con `--vision`.
- Escritura de prosa larga sostenida: generacion limpia de 1.024 tokens sin artefactos de cuantizacion.
- Decodificacion especulativa integrada de Basalt (sufijo/n-gramas) con aceptacion de 25%-67%; compatible con el drafter DFly2.1 en Basalt `v0.12.0+` / `main` (PR #4492).
- Capacidad multilingue: no disponible (el repo no declara idiomas).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo gracias al contexto nativo de 1M tokens y a la cache KV compacta que permite MLA; el modelo mantiene el historial completo de la sesion.
- Agente con uso de herramientas: el soporte verificado de tool calling paralelo en un mismo turno permite orquestar APIs en paralelo (busqueda, bases de datos, calculadoras) dentro de un flujo agentico multi-paso.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD para generar y autoverificar codigo (el benchmark de cache LRU demuestra generacion de codigo ejecutable y unit-testeado); la decodificacion especulativa con DFly2.1 alcanza 169,1 tok/s.
- Analisis de documentos extensos: con needle-in-a-haystack verificado a 5.206 tokens y contexto escalable a 64K-128K+, es adecuado para extraccion exacta de datos en archivos largos (contractos, informes, logs).
- Asistentes multimodales: con `--vision` activado, el proyector `mmproj` en BF16 permite incorporar imagenes a tareas de descripcion, extraccion o razonamiento visual.
- Generacion creativa de ficcion: el modelo mantiene prosa sostenida de 1.024 tokens a 78,6 tok/s con salida limpia, util para escritura de narrativa y roleplay (hay variantes Uncensored/Abliterated para estos casos).
- Despliegue en un solo nodo de gama alta: para entornos con una RTX PRO 6000 Blackwell (96 GB), EPYC con ~80 GiB de RAM y NVMe para la tabla Engram, sin necesidad de cluster multi-GPU.

## Benchmarks y rendimiento

Resultados verificados con `basalt serve` en 1× RTX PRO 6000 Blackwell (96 GB VRAM) + RAM EPYC, `ctx=8192`, carga en frio en 24,6 s (`cuda0=6,6 GiB`, `ram=78,2 GiB`):

| Benchmark | Resultado | Prompt (pp) | Decode (tg) | TTFT | Expert Cache |
|---|---:|---:|---:|---:|---:|
| Combinatoria matematica (4 digitos estrictamente crecientes = 126) | PASS | 59 t (0,3 s) | 80,3 tok/s (451 t) | 0,4 s | 100% hit / 0% PCIe |
| Codigo algoritmico (cache LRU O(1), ejecutado y testeado) | PASS | 86 t (0,2 s) | 83,3 tok/s (1.428 t) | 0,2 s | 100% hit / 0% PCIe |
| Tool calling paralelo (2 herramientas OpenAI en 1 turno) | PASS | 299 t (0,6 s) | 89,4 tok/s (176 t) | 0,6 s | 100% hit / 0% PCIe |
| Needle-in-a-haystack 5,2K tokens | PASS | 755 tok/s (5.206 t / 6,9 s) | 25,7 tok/s (288 t) | 7,4 s | 100% hit / 0% PCIe |
| Prosa larga sostenida (1.024 tokens) | Clean | 70 t (0,2 s) | 78,6 tok/s (1.024 t) | 0,2 s | 100% hit / 0% PCIe |
| Roleplay fantasia oscura (512 tokens, 0 rechazos) | Clean | 69 t (0,1 s) | 80,6 tok/s (512 t) | 0,1 s | 100% hit / 0% PCIe |

Con DFly2.1 en Basalt `main`/`v0.12.0+` (CUDA 13.5, `--ple-io ram`): codigo (temp=0,0) 169,1 tok/s con aceptacion del 68% y TTFT 0,2 s; matematicas (temp=0,0) 154,6 tok/s con aceptacion del 59%; roleplay creativo (temp=0,7) 115,6 tok/s con aceptacion del 52%. No se han publicado comparaciones formales con MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM minima: unos 7 GiB para capas densas residentes (6,6 GiB) mas cache de expertos calientes; con `--vram-reserve-mib 12288` se logra prefill a 4.552 tok/s con contexto de 24K.
- RAM del host: unos 80 GiB (78,2 GiB de pool NVFP4 de expertos enrutados).
- Almacenamiento NVMe: necesario para la tabla Engram de 59,01 GiB (streaming por fila sin coste de RAM).
- GPU recomendada: 1× RTX PRO 6000 Blackwell (96 GB), requisito de FP4 nativo para la velocidad NVFP4; no se han verificado otros modelos de GPU en la informacion disponible.
- Encaje en GPU de consumo: no disponible (los requisitos de hardware descritos corresponden a una GPU profesional de 96 GB; no hay datos para consumer GPU).
- Opciones de despliegue: `basalt serve` (v0.10.0+, v0.11.0+, main/v0.12.0+ con DFly2.1); variantes GGUF (`MXFP4_MOE` + `mmproj`) en los repositorios hermanos para usar con motores GGUF.
- Latencia y throughput: TTFT de 0,1-0,6 s en contextos cortos, 7,4 s en needle de 5,2K tokens; decode de 71,6-89,4 tok/s sin drafter y 115,6-169,1 tok/s con DFly2.1; carga en frio de 24,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-flash-Basalt (este) | 220B + 64B Engram | ~12B | 1M nativo | tencent-hy-license | Basalt NVFP4/Q8_0/F8_E4M3 | Hugging Face, 24.051 descargas |
| tencent/Hy4.1-flash (base BF16) | 220B + 64B Engram | ~12B | 1M nativo | tencent-hy-license | Safetensors BF16 (impl.) | Hugging Face |
| Provider/Hy4.1-flash-GGUF | 220B + 64B Engram | ~12B | 1M nativo | tencent-hy-license | GGUF MXFP4_MOE + mmproj | Hugging Face |
| Provider/Hy4.1-flash-Uncensored-Basalt | 220B + 64B Engram | ~12B | 1M nativo | tencent-hy-license | Basalt NVFP4 | Hugging Face |
| Provider/Hy4.1-flash-Uncensored-GGUF | 220B + 64B Engram | ~12B | 1M nativo | tencent-hy-license | GGUF MXFP4_MOE + mmproj | Hugging Face |

No hay en la informacion proporcionada modelos de otro fabricante comparables en la misma categoria (MoE de ~200B con contexto de 1M y vision nativa), por lo que la comparativa se limita a variantes del mismo familia.

## Limitaciones y advertencias

- La licencia `tencent-hy-license` es de tipo `other`: no se han detallado en la informacion disponible los terminos de uso comercial ni restricciones especificas; debe revisarse el archivo LICENSE antes de un despliegue productivo.
- Elrepo no declara idiomas soportados: no se puede asumir cobertura multilingue verificada.
- Requisito arquitectonico de Blackwell: la velocidad NVFP4 depende de Tensor Cores FP4 nativos; en hardware sin FP4 el rendimiento sera mucho menor o no funcionara.
- La tabla Engram de 59 GiB depende de NVMe: la latencia de lectura de disco es critica para el rendimiento global del modelo.
- Dependencia del motor Basalt: el formato `.basalt` no es un estandar abierto; la decodificacion especulativa con DFly2.1 requiere la rama `main`/`v0.12.0+` de Basalt (PR #4492) y CUDA 13.5.
- Advertencia especifica de Windows: en tarjetas de alta VRAM con WDDM, prompts de 24K-64K+ pueden derramar buffers de prefill fuera de VRAM de forma silenciosa con la reserva por defecto de 1.536 MiB; se recomienda aumentar `--vram-reserve-mib`.
- La model card indica 6/6 comprobaciones superadas sin artefactos de cuantizacion, pero no se han publicado evaluaciones formales de sesgo, alucinacion ni seguridad.
- Existen variantes Uncensored/Abliterated; el repuesto actual no indica serlo, pero el benchmark de roleplay reporta 0 rechazos, lo que sugiere una alineacion de seguridad laxa en ese dominio.
- Riesgo de alucinacion: no se han publicado metricas; el uso en contextos criticos requiere validacion adicional.

## Enlaces

- Repositorio principal: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Variante Uncensored Basalt NVFP4: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- Variante GGUF estandar: https://huggingface.co/Provider/Hy4.1-flash-GGUF
- Variante GGUF Uncensored: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de soporte DFly2.1: https://github.com/jesdga95/basalt/pull/4492
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
- No se han encontrado en la busqueda web enlaces adicionales relevantes (los resultados obtenidos son definiciones genericas del termino "provider" en diccionarios y enciclopedias).
