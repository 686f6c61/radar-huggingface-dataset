# ProjectZoomie/Qwen3.5-4B-Zoomie

## Resumen

Qwen3.5-4B-Zoomie es un paquete de pesos cuantizados del modelo base Qwen/Qwen3.5-4B, publicado por ProjectZoomie bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una redistribucion en formato propietario Zoomie (extensible .zoomie) con dos variantes de cuantizacion: NVFP4 (3,19 GiB) y NVFP4-Compact (2,69 GiB), generadas con la libreria compressed-tensors. El repositorio ocupa 6,8 GB e incluye ademas un drafter de decodificacion especulativa denominado DFlash (0,46 GiB).

El modelo hereda todas las capacidades del Qwen3.5-4B original, pero el aporte principal de este repositorio es el formato empaquetado para Zoomie, una herramienta que permite construir e inferir checkpoints cuantizados mediante recetas declarativas en `build.toml`. Para desarrolladores que despliegan modelos de 4B parametros en entornos con VRAM limitada, las variantes NVFP4 reducen el peso en disco a menos de la mitad respecto a un checkpoint FP16 (aproximadamente 8 GB) e incorporan decodificacion especulativa.

La relevancia actual es limitada pero practica: el modelo base Qwen3.5-4B es una arquitectura reciente y el formato NVFP4 apunta a GPU Blackwell y Ada con aceleracion FP4, mientras que el drafter DFlash busca reducir latencia en generacion autoregresiva. No hay informacion publicada sobre idiomas soportados, pipeline ni resultados de benchmarks en la ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; cuantizacion NVFP4 con compressed-tensors) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pack 3,19 GiB) y NVFP4-Compact (pack 2,69 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zoomie` (paquetes nativos de Zoomie); el repo declara tambien safetensors y compressed-tensors en los tags |

Detalles adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | ProjectZoomie/Qwen3.5-4B-Zoomie |
| Modelo base | Qwen/Qwen3.5-4B (commit 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Relacion con el base | quantized |
| Tamano total del repo | 6,8 GB |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-12-20 |
| Actualizado | 2026-12-25 |
| Drafter incluido | DFlash (0,46 GiB) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo nuevo: redistribuye Qwen/Qwen3.5-4B en paquetes Zoomie obtenidos mediante cuantizacion con compressed-tensors. La model card documenta que cada carpeta de variante contiene un `model.zoomie` (checkpoint sin pesos registrado), una receta, una card con el model check y un `build.toml` con la tabla `[model] pack` apuntando a la carpeta. No se especifican detalles de arquitectura interna del base (transformer, atencion, composicion de datos de entrenamiento, RLHF/DPO) ni el numero de tokens de entrenamiento en la informacion disponible.

La innovacion tecnica destacable es el uso de decodificacion especulativa: un drafter, aqui DFlash, propone varios tokens simultaneamente que el modelo principal valida, lo que acelera la generacion. DFlash se distribuye como `drafter.zoomie` junto con su propia card de autores y licencia, y se integra mediante una tabla adicional en `build.toml`. El flujo de cuantizacion NVFP4 apunta a formatos de punto flotante de 4 bits con escalas compartidas, pensados para tensor cores FP4 en hardware reciente.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3.5-4B.
- Inferencia acelerada mediante decodificacion especulativa con el drafter DFlash opcional.
- Despliegue con pesos cuantizados NVFP4 en dos niveles de compresion (3,19 GiB y 2,69 GiB), reduciendo el requisito de memoria frente a FP16.
- Construccion reproducible mediante `build.toml` con el campo `[model] pack` y `path`.
- Compatibilidad con el flujo de Zoomie para empaquetar, validar (model check) y ejecutar variantes.
- Razomiento, codigo, matematicas, tool calling, agentes o capacidades multilingues: no disponibles en la informacion proporcionada (se asumen las del modelo base, pero no estan documentadas aqui).

## Casos de uso

- Despliegue en GPU de gama alta con tensor cores FP4: las variantes NVFP4 permiten cargar un modelo de 4B en menos de 3,2 GiB de pack, encajando en VRAM de 8-12 GB y acelerando la generacion en arquitecturas Blackwell o Ada.
- Inferencia de baja latencia en produccion: activar el drafter DFlash (0,46 GiB) reduce el numero de pasos de decodificacion, adecuado para APIs interactivas con presupuestos de latencia estrictos.
- Entornos con memoria muy restringida: la variante NVFP4-Compact (2,69 GiB) es util para portatiles con GPU consumer de 6 u 8 GB de VRAM o contenedores con limites de memoria exigentes.
- Pipelines reproducibles en CI/CD: el `build.toml` con `[model] pack` permite construir la variante exacta desde la receta, lo que facilita la verificacion de builds en integracion continua.
- Prototipado de decodificacion especulativa: investigadores pueden evaluar el impacto de DFlash sobre throughput y ratio de aceptacion usando el mismo checkpoint base.
- Distribucion interna de checkpoints ligeros: equipos que quieran evitar descargar 8 GB por nodo pueden servir los packs NVFP4 desde un registro propio y reconstruir en cada host.
- Comparativas de cuantizacion: sirve como referencia para medir perdida de calidad entre NVFP4 y NVFP4-Compact frente a FP16 del Qwen3.5-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de ratio de aceptacion del drafter DFlash. Tampoco se reportan estimaciones de throughput o latencia con las variantes NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, el pack NVFP4 pesa 3,19 GiB y el NVFP4-Compact 2,69 GiB, a los que hay que sumar activaciones, buffers de contexto y overhead del runtime (no cuantificado en la informacion dada).
- GPU recomendadas: no especificadas. El formato NVFP4 se orienta a GPU con tensor cores FP4 (familia Blackwell y adaptaciones en Ada), segun la convencion del formato.
- GPU consumer: los packs de menos de 3,2 GiB son compatibles en terminos de capacidad con GPU de 8 GB o mas, siempre que el runtime soporte FP4 y la atencion KV entre en el presupuesto restante; no hay confirmacion oficial.
- Opciones de despliegue: Zoomie (runtime y CLI propios) con `build.toml`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el drafter DFlash esta disenado para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | no disponible | safetensors | no disponible en esta ficha | Original sin cuantizar; mayor peso en disco |
| Qwen3.5-4B-Zoomie NVFP4 | 4B | no disponible | `.zoomie` (NVFP4) | Apache 2.0 | Pack de 3,19 GiB, drafter DFlash opcional |
| Qwen3.5-4B-Zoomie NVFP4-Compact | 4B | no disponible | `.zoomie` (NVFP4) | Apache 2.0 | Pack de 2,69 GiB, mayor compresion |
| Otros modelos de 4B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados para comparar |

## Limitaciones y advertencias

- El repositorio no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad: se heredan los del modelo base Qwen3.5-4B, no detallados aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una cuantizacion a 4 bits, puede haber degradacion respecto a FP16 que no esta medida.
- Idiomas soportados: no disponibles en la ficha; no asumir multilingue sin consultar la card de Qwen3.5-4B.
- Licencia Apache 2.0: permite uso comercial, pero hay que verificar la licencia del modelo base Qwen3.5-4B (no indicada en la informacion proporcionada) y la del drafter DFlash, que tiene card propia con autores y licencia separados.
- El formato `.zoomie` es propietario de Zoomie: la portabilidad a otros runtimes (vLLM, llama.cpp, Ollama, TGI) no esta garantizada y no se documenta.
- Los paquetes contienen checkpoints registrados "sin pesos" junto a los packs: revisar `build.toml` antes de integrar en produccion para evitar builds inconsistentes.
- Repositorio con 0 descargas y 0 likes y actualizado el 2026-12-25: no existe validacion comunitaria ni reportes independientes de calidad o estabilidad.
- No se especifica hardware minimo ni soporte FP4 en runtime: ejecutar NVFP4 en GPU sin tensor cores FP4 puede provocar fallback a emulacion y degradar el rendimiento.

## Enlaces

- [Hugging Face: ProjectZoomie/Qwen3.5-4B-Zoomie](https://huggingface.co/ProjectZoomie/Qwen3.5-4B-Zoomie)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Zoomie (repositorio GitHub)](https://github.com/dillon-blake/Zoomie)
- [Variante NVFP4: README](https://huggingface.co/ProjectZoomie/Qwen3.5-4B-Zoomie/blob/main/nvfp4/README.md)
- [Variante NVFP4-Compact: README](https://huggingface.co/ProjectZoomie/Qwen3.5-4B-Zoomie/blob/main/nvfp4-compact/README.md)
- [Drafter DFlash: README](https://huggingface.co/ProjectZoomie/Qwen3.5-4B-Zoomie/blob/main/dflash/README.md)
