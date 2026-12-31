# oteam/membranempnn-global

## Resumen

MembraneMPNN (variante global) es un modelo de diseño inverso de proteínas de membrana desarrollado por el equipo OFoldX de OTeam AI4S, basado en la arquitectura ProteinMPNN/LigandMPNN de Justas Dauparas y colaboradores. Dado un esqueleto proteico fijo (átomos N, CA, C y O) y una etiqueta global de entorno membranoso (0 para proteínas solubles, 1 para proteínas transmembrana), el modelo predice de forma autorregresiva la identidad de los residuos aminoacídicos mediante un decodificador de paso de mensajes sobre un grafo espacial de residuos.

Con 1,69 millones de parámetros, 3 bloques de codificador y 3 de decodificador, un tamaño oculto de 128 y 48 vecinos por residuo, es un modelo muy ligero (0,168 GFLOPs por pasada) pensado para integrarse en pipelines de diseño computacional de proteínas. Su relevancia radica en que añade condicionamiento membranoso explícito a la familia MPNN, algo que las versiones originales de ProteinMPNN no contemplaban, permitiendo diseñar secuencias compatibles con entornos transmembrana.

Es importante señalar que se trata de una implementación no oficial publicada por OFoldX; el repositorio oficial de referencia es LigandMPNN (dauparas/LigandMPNN).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MPNN (message passing neural network) con codificador y decodificador autorregresivo sobre grafo espacial de residuos |
| Parametros totales | 1.690.744 (1,691 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de 48 vecinos por residuo en el grafo espacial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de biología computacional, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería ofoldx) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Atomos de backbone | N, CA, C, O |
| Tamano oculto (hidden size) | 128 |
| Bloques de codificador | 3 |
| Bloques de decodificador | 3 |
| Vecinos por residuo | 48 |
| FLOPs (forward) | 0,168 G |
| MACs (forward) | 0,084 G |
| Etiqueta global | 0 = proteina soluble, 1 = proteina transmembrana |

## Arquitectura y entrenamiento

MembraneMPNN es un modelo de diseño inverso de proteínas (inverse folding) de tipo MPNN autorregresivo. Codifica la geometría del esqueleto proteico (átomos N, CA, C y O) como un grafo espacial de residuos con 48 vecinos por nodo, y predice las identidades aminoacídicas mediante un decodificador de paso de mensajes con 3 bloques de codificador y 3 de decodificador, tamaño oculto 128. La innovación respecto a ProteinMPNN es el condicionamiento adicional mediante etiquetas de membrana: en esta variante global, una etiqueta escalar (0 o 1) se aplica a todos los residuos proteicos retenidos, indicando si la proteína es soluble o transmembrana.

El modelo se entrena para recuperar secuencias proteicas a partir de la geometría del esqueleto y las etiquetas de entorno membranoso. La model card menciona una sección de detalles de entrenamiento (Training Data) pero el contenido proporcionado está truncado, por lo que no se dispone del número de tokens, composición del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a este dominio). El modelo soporta durante la generación posiciones fijas, identidades ligadas, restricciones de aminoácidos específicas por posición y sesgos de logits.

## Capacidades

- Diseño de secuencias proteicas condicionado a un esqueleto fijo (fixed-backbone design) con etiqueta global de membrana.
- Puntuación (scoring) de secuencias existentes: devuelve la log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Generación autorregresiva con múltiples órdenes de decodificación (parámetro `num_decoding_orders`, con semilla configurable).
- Soporte de posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y sesgos de logits durante la generación.
- Condicionamiento membranoso global (0 soluble / 1 transmembrana); existe una variante hermana `membranempnn-per-residue` con etiquetas por residuo (0 expuesto/otro, 1 interfaz de membrana, 2 enterrado en membrana).
- Integración con un MPNN Packer independiente para generar coordenadas de cadenas laterales tras el diseño de secuencia (pipeline `MembraneMpnnDesignAndPackPipeline`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Diseño de secuencias para proteínas transmembrana: dado un esqueleto de proteína de membrana (por ejemplo, un receptor o un canal), se ejecuta el pipeline `design` con `membrane_labels=1` para obtener secuencias candidatas compatibles con el entorno transmembrana, algo que ProteinMPNN original no condiciona explícitamente.
- Rediseño de proteínas solubles: con `membrane_labels=0` se pueden rediseñar secuencias de proteínas solubles manteniendo el esqueleto, útil para optimizar estabilidad o expresión sin alterar el plegamiento.
- Puntuación de secuencias candidatas: el pipeline `score` devuelve la NLL global y por residuo, permitiendo filtrar y clasificar bibliotecas de secuencias generadas por otros métodos según su compatibilidad con el esqueleto y la etiqueta de membrana.
- Diseño con restricciones específicas: fijar posiciones clave (por ejemplo, residuos catalíticos o de unión) y aplicar restricciones de aminoácidos por posición o sesgos de logits para explorar variantes controladas de una proteína de membrana.
- Integración en pipelines de diseño y empaquetado: combinar el diseño de secuencia con el MPNN Packer para generar coordenadas de cadenas laterales y obtener modelos estructurales completos listos para evaluación o simulación.
- Cribado computacional en biología estructural: al ser un modelo de 1,69 M de parámetros y 0,168 GFLOPs por pasada, permite evaluar grandes bibliotecas de esqueletos y secuencias en CPU o GPU modesta dentro de flujos de trabajo de diseño de proteínas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,69 M de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 6,8 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo actual.
- Opciones de despliegue: la librería `ofoldx` (instalable vía `pip install ofoldx`), con pipelines `design` y `score`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; los FLOPs/MACs reportados (0,168 G / 0,084 G) corresponden a una única pasada forward sobre una entrada sintética pequeña usada en el ejemplo de la API.

## Comparativa con modelos similares

| Modelo | Parametros | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| MembraneMPNN (global) | 1,691 M | Esqueleto + etiqueta global de membrana | AGPL-3.0 | Hugging Face (oteam/membranempnn-global) |
| MembraneMPNN (per-residue) | no disponible | Esqueleto + etiqueta por residuo (0/1/2) | AGPL-3.0 | Hugging Face (oteam/membranempnn-per-residue) |
| ProteinMPNN (base) | no disponible | Solo esqueleto | MIT (repositorio oficial) | GitHub dauparas/ProteinMPNN |
| LigandMPNN | no disponible | Esqueleto + contexto atómico (ligandos, iones, etc.) | MIT (repositorio oficial) | GitHub dauparas/LigandMPNN |

Nota: los datos de parámetros de ProteinMPNN y LigandMPNN no están disponibles en la información proporcionada. MembraneMPNN se distingue por el condicionamiento membranoso explícito, ausente en ProteinMPNN y no orientado específicamente a membranas en LigandMPNN.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que se trata de una implementación no oficial de MembraneMPNN escrita por el equipo OFoldX, no por los autores originales; el repositorio oficial es dauparas/LigandMPNN.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos o servicios en red puede obligar a liberar el código fuente derivado. Revisar implicaciones legales antes de usar en producción.
- Dependencia de la librería `ofoldx`: los pesos requieren esta librería para cargarse e inferirse; no hay formatos alternativos (GGUF, ONNX) documentados.
- Etiqueta global única: esta variante aplica una sola etiqueta a todos los residuos, por lo que no distingue entre regiones expuestas, de interfaz o enterradas en membrana; para eso existe la variante per-residue.
- Riesgo de alucinación en el sentido biológico: como todo modelo generativo de secuencias, puede producir secuencias plausibles pero no funcionales; se recomienda validación experimental o filtrado con scoring y predictores estructurales.
- Sesgos de datos: no se dispone de información sobre la composición del dataset de entrenamiento (la sección Training Data está truncada), por lo que se desconocen sesgos hacia ciertos tipos de proteínas o familias.
- Sin benchmarks publicados: no hay métricas de rendimiento (recuperación de secuencia, perplejidad, etc.) en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Contexto y cuantización: no se documentan opciones de cuantización ni límites de longitud de proteína; el grafo espacial usa 48 vecinos por residuo, lo que puede limitar el rendimiento en estructuras muy grandes o con cadenas múltiples.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/membranempnn-global
- Variante per-residue: https://huggingface.co/oteam/membranempnn-per-residue
- Código OFoldX (membranempnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/membranempnn
- Guía de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Librería ofoldx: https://ofoldx.valtech.ai/
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Paper ProteinMPNN: https://doi.org/10.1126/science.add2187
- Paper LigandMPNN: https://doi.org/10.1038/s41592-025-02626-1
