# Pi-y/DuetQ-N-PixArt-Sigma-XL-2-1024-MS-W4A16

## Resumen

DuetQ-N · PixArt-Σ XL/2 · W4A16 es un checkpoint cuantizado del modelo de generación de imágenes texto-a-imagen PixArt-Sigma-XL-2-1024-MS, desarrollado por el autor Pi-y como una publicación derivada (release) de su método de cuantización DuetQ-N. El modelo resuelve el problema del alto coste de almacenamiento y memoria del transformer de difusión original: almacena las 280 matrices de proyección de atención y feedforward en 4 bits por índice, con un libro de códigos no uniforme de 16 niveles por canal de salida.

El checkpoint ocupa 298,01 MiB (0,3 GB en el repositorio) y comprime el payload de tensores del transformer de 1,138 GiB en FP16 a 0,321 GiB, una reducción del 71,8 % (ratio de compresión de 3,54×). El texto codificador, el VAE, el scheduler y el resto de parámetros del transformer se descargan del snapshot original de PixArt-Σ fijado en la revisión `e102b3591cc82e97071b8b4cb90d834d0c487207`. El modelo genera imágenes de 1024 × 1024 píxeles con 20 pasos de denoising y guidance scale 4,5.

Es relevante ahora porque demuestra que una cuantización no uniforme por canal (DuetQ-N) reduce la FID frente al modelo FP16 un 67,0 % en comparación con la adaptación ViDiT-Q de cuantización afín de 4 bits, manteniendo el formato W4A16 y sin requerir kernels CUDA personalizados para la evaluación de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (PixArt-Σ XL/2), cuantizado en las 280 matrices de proyección de atención y feedforward |
| Parametros totales | 1.221.712.192 bytes de parámetros FP16 en el transformer original; 594.542.592 pesos cuantizados en el checkpoint DuetQ-N |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no se especifica ventana de texto) |
| Tipos de cuantizacion | W4A16: 4 bits por índice con libro de códigos de 16 niveles FP16 por canal de salida, escalas de entrada con signo y factor Hadamard compartido |
| Idiomas soportados | No disponibles |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (payload de 298,01 MiB con proyecciones empaquetadas, libros de códigos, escalas y factor Hadamard) |

## Arquitectura y entrenamiento

El checkpoint deriva del transformer de difusión PixArt-Σ XL/2 en su variante de 1024 × 1024 con múltiples resoluciones (MS). El método DuetQ-N cuantiza las 280 matrices de proyección de atención y feedforward a 4 bits por índice, empleando un libro de códigos no uniforme de 16 niveles por canal de salida con valores de reconstrucción en FP16. Cada matriz se reconstruye en una base de entrada transformada mediante un factor Hadamard normalizado y un escalado de canal con signo; el bias original se conserva.

No se describe un proceso de entrenamiento adicional: la cuantización se ajusta con 16 prompts de calibración, las mismas condiciones que la adaptación ViDiT-Q empleada como referencia. No hay datos sobre RLHF, DPO ni composición de datasets de entrenamiento en la información disponible. La evaluación de fidelidad se realizó con 10.000 subtítulos de validación de COCO 2014, imágenes de 1024 × 1024, 20 pasos de denoising y guidance scale 4,5 sobre GPUs NVIDIA A800.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024 × 1024 píxeles.
- Reproducibilidad de semillas dentro de un mismo entorno de ejecución (runtime); cambios de hardware o librerías pueden afectar a píxeles individuales.
- Evaluación de fidelidad a FP16 mediante métricas FID y similitud coseno de características emparejadas.
- Verificación de integridad del checkpoint con `--verify` en CPU sin descargar el pipeline base (comprueba el digest SHA-256 y decodifica los 594.542.592 pesos cuantizados).
- Modo offline si se dispone del snapshot upstream completo en la revisión fijada.
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de ilustraciones a 1024 × 1024 en entornos con VRAM limitada: el payload del transformer se reduce de 1,138 GiB a 0,321 GiB, permitiendo cargar el modelo en GPUs con menos memoria que el FP16 original, aunque el texto codificador y el VAE añaden sobrecoste.
- Evaluación de métodos de cuantización en investigación: el checkpoint sirve como referencia reproducible (semillas y prompts fijos) para comparar DuetQ-N frente a ViDiT-Q u otras técnicas W4A16 en FID y similitud coseno.
- Prototipado de pipelines texto-a-imagen con `diffusers==0.35.2` y `transformers==4.57.1`: el generador incluido usa el scheduler DPM upstream y permite integrar el modelo en scripts de generación automática con `--prompt` y `--seed`.
- Publicación de derivados cuantizados bajo licence Open RAIL++-M: útil para proyectos que necesitan distribuir pesos compactos (298,01 MiB de payload) manteniendo las restricciones de uso de la licencia original.
- Reproducción de benchmarks de fidelidad: el script `--verify` y la documentación de 10.000 prompts COCO permiten replicar las métricas publicadas (FID 3,404 y coseno 0,9011) en GPUs A800 o equivalentes.
- Generación offline en entornos aislados: con el snapshot upstream completo en disco y la opción `--offline --base`, se puede ejecutar el pipeline sin conexión, adecuado para auditorías o entornos con requisitos de seguridad.

## Benchmarks y rendimiento

| Metodo | Pesos / activaciones | FID respecto a FP16 (↓) | Coseno de caracteristicas emparejadas (↑) |
|---|---:|---:|---:|
| ViDiT-Q (adaptacion de una ronda) | W4A16 | 10,318 | 0,8124 |
| DuetQ-N | W4A16 | 3,404 | 0,9011 |

DuetQ-N reduce la FID respecto a FP16 un 67,0 % y obtiene mayor similitud coseno en 9.382 de 10.000 prompts. Ambas métricas miden fidelidad a FP16, no alineación con el subtítulo ni preferencia humana.

| Transformer | Payload de pesos (GiB) | Compresion |
|---|---:|---:|
| FP16 original | 1,138 | 1,00× |
| DuetQ-N W4A16 | 0,321 | 3,54× |

La reducción del payload de tensores es del 71,8 % (ratio 3,54×). El original contiene 1.221.712.192 bytes de parámetros FP16; DuetQ-N usa 312.387.840 bytes de tensores empaquetados y transformaciones más 32.627.008 bytes de parámetros FP16 sin cambios. Estas cifras excluyen cabeceras de serialización, texto codificador, VAE y snapshot base descargado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que la memoria GPU pico depende del pipeline completo y que la implementación de referencia expande las proyecciones una vez en memoria.
- GPU recomendadas: NVIDIA con CUDA (el autor recomienda GPU NVIDIA con PyTorch CUDA 12.4 en Linux); los benchmarks se obtuvieron en NVIDIA A800.
- Cabe en consumer GPU: no disponible; no se documenta compatibilidad con RTX 4090 ni GPUs de consumo.
- Opciones de despliegue: `diffusers` + `transformers` + `accelerate` + `safetensors` con un script `generate.py` de referencia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM).
- Latencia y throughput: no disponibles.
- Compatibilidad CUDA: los kernels que esperan pesos INT4 afín o activaciones INT8 requieren cambios; la ruta W4A8 de ViDiT-Q no puede consumir directamente este checkpoint W4A16. Esta release incluye solo el desempaquetador de referencia y el generador.

## Comparativa con modelos similares

| Modelo | Parametros del transformer | Contexto | Rendimiento (fidelidad a FP16) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| DuetQ-N W4A16 (este) | Payload 0,321 GiB (594.542.592 pesos cuantizados) | No aplica (texto-a-imagen) | FID 3,404; coseno 0,9011 | Open RAIL++-M | Hugging Face (Pi-y) |
| ViDiT-Q W4A16 (adaptación) | Mismas 280 proyecciones, 16 prompts de calibración | No aplica | FID 10,318; coseno 0,8124 | Según proyecto ViDiT-Q (no disponible) | GitHub thu-nics/ViDiT-Q |
| PixArt-Σ XL/2 FP16 original | 1,221,712,192 bytes FP16 (1,138 GiB) | No aplica | Referencia (FID 0) | Open RAIL++-M | Hugging Face (PixArt-alpha) |

## Limitaciones y advertencias

- Riesgo de alucinación visual: el modelo es de difusión; las métricas publicadas miden fidelidad a FP16, no alineación con el subtítulo ni preferencia humana, por lo que la calidad semántica puede degradarse respecto al original.
- Sesgos: no se documentan sesgos específicos; hereda los del modelo base PixArt-Σ y su dataset de entrenamiento no detallado.
- Limitaciones de idioma y contexto: no se especifican idiomas soportados ni longitud de contexto textual; la información está marcada como no disponible.
- Licencia: sujeta a CreativeML Open RAIL++-M, incluidas las restricciones de uso del párrafo 5 y el Anexo A; estas condiciones se aplican a este derivado y deben acompañar a cualquier redistribución. Uso comercial permitido con las restricciones de la licencia.
- Caveats de producción: el loader de referencia descarga el snapshot upstream completo (incluido el transformer original) en el primer uso y luego reemplaza las 280 proyecciones; hay que reservar espacio para ambas descargas. Cargar la matriz reconstruida en una capa lineal ordinaria sin la transformada de Hadamard normalizada y el escalado con signo cambia la salida.
- Compatibilidad de kernels: el checkpoint no es directamente consumible por rutas W4A8 ni por kernels INT4 afín estándar; se requiere un kernel de tabla de consulta (lookup) o el desempaquetador de referencia.
- Reproducibilidad: las semillas son reproducibles dentro de un mismo runtime; cambios de hardware o librerías pueden alterar píxeles individuales.
- Comunidad: el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte y la validación externa son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Pi-y/DuetQ-N-PixArt-Sigma-XL-2-1024-MS-W4A16
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS/tree/e102b3591cc82e97071b8b4cb90d834d0c487207
- Repositorio ViDiT-Q: https://github.com/thu-nics/ViDiT-Q
- Licencia: LICENSE.md incluido en el repositorio del modelo (CreativeML Open RAIL++-M)
