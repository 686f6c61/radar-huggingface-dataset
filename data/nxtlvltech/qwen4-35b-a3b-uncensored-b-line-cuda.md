# nxtlvltech/Qwen4-35B-A3B-Uncensored-B-Line-CUDA

## Resumen

Qwen4-35B-A3B-Uncensored-B-Line-CUDA es un empaquetado de pesos cuantizados derivado del ajuste fino sin censura OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez parte del modelo base Qwen/Qwen4-35B-A3B (licencia Apache-2.0). Lo publica el usuario nxtlvltech en Hugging Face y esta pensado para ejecutarse con el motor B-Line CUDA en GPUs NVIDIA con entre 6 GB y 24 GB de VRAM, tanto en Windows 11/WSL2 como en Linux.

El paquete no es un unico fichero de pesos, sino un conjunto de artefactos especializados: un tronco denso cuantizado (Recipe A3), expertos enrutados en INT4-g128, las capas PLE en NF4-g32, un drafter especulativo lossless DBlaze de 302 MiB y una tabla de ranking de expertos calientes XRC1. Todo suma 29,4 GiB verificados con SHA256SUMS. La arquitectura indicada en las etiquetas es MoE con 35B de parametros totales y 3B activos por token, con una ventana de contexto declarada de hasta 512K tokens.

Su relevancia actual es acotada pero especifica: permite llevar un MoE de 35B sin censura a portatiles y equipos de escritorio con RTX de gama media-alta, combinando cuantizacion agresiva con decodificacion especulativa para reducir la penalizacion de latencia. Es un artefacto recien publicado (27 de diciembre de 2026), sin descargas ni valoraciones, orientado a usuarios experimentados del ecosistema B-Line.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); el empaquetado emplea tronco denso Recipe A3, expertos enrutados INT4-g128, capas PLE NF4-g32 y drafter especulativo DBlaze |
| Parametros totales | 35B (segun el nombre del modelo y el base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | Hasta 512K tokens (declarado para el pack B-Line CUDA) |
| Tipos de cuantizacion | INT4-g128 para expertos enrutados; tronco denso cuantizado (Recipe A3); NF4-g32 para PLE; drafter DBlaze de 302 MiB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formatos propios: dense_trunk.bin, experts_tier3.blt3, ple_nf4.bin, drafter_dblaze2.bin, hot-rank.xrc, junto con config.json, generation_config.json, manifest.json, tokenizer.json, tokenizer_config.json y tiktoken.model |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura MoE de 35B de parametros totales y 3B activos por token, segun el nombre y las etiquetas del repositorio. El empaquetado de nxtlvltech reorganiza los pesos en cuatro componentes: un tronco denso cuantizado con Recipe A3 (2,90 GiB), expertos enrutados en formato .blt3 (15,47 GiB) cuantizados a INT4 con grupos de 128, capas PLE en NF4 con grupos de 32 (10,73 GiB) y una tabla XRC1 de ranking de expertos calientes (82 KiB) para gestionar el enrutado y la carga de expertos.

Sobre esta base se anade decodificacion especulativa: un drafter DBlaze de 302 MiB descrito como lossless, con su drafter_config.json. El objetivo declarado del pack es ejecutar el modelo en RTX con 6-24 GB de VRAM y hasta 512K de contexto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el ajuste fino OBLITERATED uso tecnicas como RLHF o DPO. El origen es un ajuste fino "uncensored" que elimina o reduce los rechazos del modelo base Qwen4-35B-A3B.

## Capacidades

- Generacion de texto autoregresiva sobre un modelo base de proposito general Qwen4.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Comunidad "uncensored": el ajuste fino OBLITERATED elimina o reduce los mecanismos de rechazo del modelo base.
- Decodificacion especulativa integrada mediante drafter DBlaze para reducir latencia.
- Gestion optimizada de expertos calientes mediante tabla XRC1.
- Ventana de contexto declarada de hasta 512K tokens en el pack B-Line CUDA.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling y comportamiento de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en portatiles con RTX: el pack esta disenado expresamente para GPUs con 6-24 GB de VRAM en Windows 11/WSL2 y Linux, por lo que permite ejecutar un modelo MoE de 35B en equipos de consumo con la combinacion de INT4 y drafter especulativo.
- Procesamiento de documentos extensos: la ventana declarada de hasta 512K tokens permite resumir, extraer informacion o responder preguntas sobre libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Investigacion en seguridad y alineamiento: al ser una variante sin censura derivada de un ajuste fino OBLITERATED, resulta util para estudiar comportamientos del modelo base cuando se retiran los mecanismos de rechazo y comprobar su robustez.
- Generacion de contenido creativo sin filtros editoriales: redaccion de ficcion, guiones o material de divulgacion donde los filtros del modelo base resultan demasiado restrictivos, ejecutado en hardware local por privacidad.
- Desarrollo y evaluacion de cuantizacion: el empaquetado separa tronco denso, expertos enrutados, PLE y drafter, lo que facilita medir el impacto de INT4-g128, NF4-g32 y la decodificacion especulativa sobre calidad y velocidad frente a pesos de mayor precision.
- Integracion en pipelines offline de investigacion: para entornos sin conexion donde se requiere un modelo de 35B activando solo 3B por token y sin depender de servicios en la nube.
- Pruebas de verificación de integridad en produccion: el repositorio incluye SHA256SUMS y manifest.json para validar los 29,4 GiB antes de desplegarlos en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack requiere entre 6 GB y 24 GB de VRAM segun el autor; el total de artefactos pesa 29,4 GiB, por lo que en el extremo bajo (6 GB) la carga depende de la gestion por capas y del enrutado de expertos de B-Line.
- GPUs objetivo: NVIDIA RTX en Windows 11/WSL2 y Linux; en el rango de 6-24 GB de VRAM encajan tarjetas como RTX 3060/4060 (8-12 GB), RTX 4080/4090 (16-24 GB) y presumiblemente portatiles de gama alta con 16-24 GB.
- GPUs de datacenter (A100, H100): no mencionadas en la documentacion del pack, que esta orientado a GPUs RTX de consumo.
- Motor de despliegue: B-Line CUDA (repositorio https://github.com/nxtlvlyt/b-line). No se mencionan soporte para vLLM, llama.cpp, Ollama o TGI.
- Decodificacion especulativa: incluye un drafter DBlaze de 302 MiB, lossless, para reducir la latencia de generacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nxtlvltech/Qwen4-35B-A3B-Uncensored-B-Line-CUDA | 35B totales / 3B activos | Hasta 512K (declarado) | Apache-2.0 | Pack cuantizado INT4/NF4 para B-Line CUDA, drafter DBlaze incluido |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | No disponible | Apache-2.0 (heredada del base) | Ajuste fino sin censura del que deriva este pack; pesos sin cuantizacion especifica del pack B-Line |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache-2.0 | Modelo base original con censura estandar |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para cuantificar diferencias entre estas variantes.

## Limitaciones y advertencias

- Variante "uncensored": al derivar de un ajuste fino OBLITERATED se espera una reduccion de los mecanismos de rechazo del modelo base; puede producir contenido inapropiado, inseguro o no alineado con politicas corporativas, y el responsable del despliegue asume ese riesgo.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad para esta variante concreta; el ajuste fino sin censura puede degradar la calidad respecto al modelo base original.
- Idiomas: no se especifican los idiomas soportados; no se debe asumir multilingue completo sin verificacion.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantia sobre las responsabilidades derivadas del contenido generado por una variante sin censura.
- Compatibilidad restringida: los pesos emplean formatos propios (.blt3, .xrc, DBlaze) y requieren el motor B-Line CUDA; no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI segun la documentacion disponible.
- Requisitos de verificacion: el autor recomienda comprobar la integridad con sha256sum -c SHA256SUMS antes de usar los 29,4 GiB de artefactos.
- Contexto: aunque se declara hasta 512K tokens, el rango de VRAM (6-24 GB) y el empaquetado sugieren que la ventana efectiva dependera de la GPU y de la configuracion de B-Line; no hay mediciones publicadas de calidad con contextos extremos.
- Madurez: repositorio recien publicado (27 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-Uncensored-B-Line-CUDA
- Modelo base del ajuste fino OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor B-Line en GitHub: https://github.com/nxtlvlyt/b-line
- Perfil del autor: https://huggingface.co/nxtlvltech
- Perfil de X del autor: https://x.com/nxtlvltech
