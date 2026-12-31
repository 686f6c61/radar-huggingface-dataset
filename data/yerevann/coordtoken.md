# yerevann/CoordToken

## Resumen

CoordToken es un tokenizador de geometría molecular 3D desarrollado por el grupo YerevaNN (Filya Geikyan, Vladimir Tarasov, Menua Bedrosian, Narek Abelyan y Hrant Khachatrian). Convierte las coordenadas 3D de los átomos pesados de una molécula, alineadas con su SMILES, en códigos discretos compactos de 12 bits por átomo pesado más un registro molecular también de 12 bits, con un codebook de 4096 entradas. El objetivo es habilitar la generación autorregresiva de conformeros 3D tratando la geometría molecular como una secuencia de tokens discretos, del mismo modo que un modelo de lenguaje trata el texto.

La pieza central es un autoencoder transformer de 202M parámetros (8 capas de encoder y 8 de decoder, `d_model = 1024`) con cuantización escalar finita mejorada (iFSQ). El repositorio publica dos checkpoints: uno entrenado sobre un corpus mixto de 189,8M conformeros de 19 fuentes y otro sobre el split oficial de entrenamiento de ∇²DFT (8,79M conformeros). Ambos logran errores de reconstrucción de 0,05–0,09 Å de RMSD no alineado, lo que sitúa la pérdida de fidelidad geométrica en el orden de una centésima de angstrom.

Su relevancia actual es doble: por un lado, ofrece una representación discreta de geometría 3D que reduce drásticamente la longitud de secuencia frente a representaciones continuas; por otro, el tokenizador congelado alimenta la familia MolQwen3D de generadores autorregresivos de conformeros inicializados desde Qwen3-0.6B y Qwen3-1.7B, lo que conecta la quimioinformática 3D con la infraestructura de modelos de lenguaje existente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer (8 capas encoder + 8 capas decoder) con cuantización escalar finita mejorada (iFSQ) |
| Parámetros totales | 202M (ambos checkpoints, `d_model = 1024`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un tokenizador; la longitud depende del número de átomos pesados de la molécula) |
| Tipos de cuantización | iFSQ de 12 bits (`D_z = 12`, codebook de 4096 entradas) |
| Idiomas soportados | No disponible (modelo de quimioinformática, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), 1,6 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

CoordToken es un autoencoder transformer simétrico con 8 capas de encoder y 8 de decoder, ancho `d_model = 1024` y 202M parámetros. La entrada son las coordenadas 3D de los átomos pesados alineadas con la estructura SMILES de la molécula; la salida es una secuencia de códigos discretos producida por cuantización escalar finita mejorada (iFSQ) con 12 bits por átomo pesado, a la que se añade un registro molecular de 12 bits que actúa como resumen global de la geometría. El codebook tiene 4096 entradas (2¹²).

Se publican dos checkpoints con presupuestos de entrenamiento distintos. El checkpoint `full/` se entrenó 2 épocas sobre un corpus mixto de 189,8M conformeros procedente de 19 fuentes; logra 0,062 Å de RMSD no alineado en métrica micro y 0,090 Å en métrica macro sobre las 19 fuentes de test, con un 98,0 % de validez en las 12 comprobaciones de PoseBusters (frente al 97,8 % de la entrada). El checkpoint `nabla2dft/` se entrenó 22 épocas sobre el split oficial de entrenamiento de ∇²DFT (8,79M conformeros) y alcanza 0,051 Å en conformaciones, 0,052 Å en estructuras y 0,051 Å en scaffolds. No se documenta en la información disponible el uso de RLHF o DPO, ni la composición detallada del dataset más allá de las 19 fuentes citadas.

## Capacidades

- Tokenización de geometría molecular 3D: mapea coordenadas de átomos pesados a códigos discretos de 12 bits por átomo más un registro molecular de 12 bits.
- Reconstrucción fiel de conformeros: RMSD no alineado de 0,051–0,090 Å según checkpoint y métrica.
- Preservación de validez química: 98,0 % de validez en 12 comprobaciones PoseBusters en el checkpoint `full/`, comparable al 97,8 % de la entrada.
- Representación compacta apta para generación autorregresiva: el tokenizador congelado alimenta la familia MolQwen3D (0.6B y 1.7B) para generación de conformeros condicionada por SMILES.
- Generalización entre fuentes: el checkpoint `full/` se evaluó sobre 19 fuentes de test distintas.
- Compatibilidad con el ecosistema de modelos de lenguaje: los modelos MolQwen3D se inicializan desde Qwen3-0.6B y Qwen3-1.7B.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo; no aplican a este tipo de modelo.

## Casos de uso

- Generación de conformeros 3D para cribado virtual: tokenizar la geometría de una molécula candidata y usar los tokens como objetivo de un modelo autorregresivo (MolQwen3D) para muestrear conformaciones plausibles antes de cálculos de docking.
- Enriquecimiento de bases de datos químicas: convertir conformeros almacenados en coordenadas continuas a representaciones discretas de 12 bits por átomo para reducir el espacio de almacenamiento y facilitar búsquedas por similitud geométrica.
- Preentrenamiento de modelos generativos de moléculas: emplear el tokenizador congelado como capa de vocabulario geométrico al entrenar modelos de lenguaje adaptados a química, aprovechando que ya está validado con RMSD sub-0,1 Å.
- Validación de pipelines de quimioinformática: usar la métrica de reconstrucción y la tasa de validez PoseBusters como referencia para comprobar que una representación interna no degrada la geometría de entrada.
- Fine-tuning específico de dominio: partir del checkpoint `nabla2dft/` (entrenado sobre 8,79M conformeros de ∇²DFT) para tareas que requieran fidelidad en estructuras y scaffolds de datos DFT.
- Investigación en tokenización discreta de geometría: comparar iFSQ de 12 bits frente a otras estrategias de cuantización (VQ, FSQ estándar) en términos de RMSD y validez química.
- Integración en flujos de diseño de fármacos asistido por IA: combinar la generación autorregresiva de conformeros con modelos de predicción de propiedades para priorizar moléculas antes de la síntesis.

## Benchmarks y rendimiento

| Checkpoint | Corpus de entrenamiento | Épocas | RMSD no alineado | Validez PoseBusters |
|---|---|---|---|---|
| `full/` | 189,8M conformeros (19 fuentes) | 2 | 0,062 Å micro / 0,090 Å macro | 98,0 % (12 checks; entrada 97,8 %) |
| `nabla2dft/` | ∇²DFT train (8,79M conformeros) | 22 | 0,051 Å conformaciones / 0,052 Å estructuras / 0,051 Å scaffolds | No disponible |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de reconstrucción y validez anteriores. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de generación de conformeros para los modelos MolQwen3D en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia del tokenizador: el checkpoint `model.pt` ocupa 1,6 GB en el repositorio; con 202M parámetros en precisión completa (fp32) se sitúa en torno a 1,6–2 GB de VRAM, y en fp16/bf16 alrededor de 0,8–1 GB. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM libre para el tokenizador. Para los modelos MolQwen3D asociados (0.6B y 1.7B) se recomienda al menos una RTX 3090/4090 o una A100/H100 para lotes grandes.
- Compatibilidad con GPU de consumo: sí, el tokenizador cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; los modelos MolQwen3D de 0.6B y 1.7B también caben en GPUs de consumo con cuantización.
- Opciones de despliegue: el tokenizador se distribuye como `model.pt` (PyTorch) con código en el repositorio `YerevaNN/CoordToken`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El entrenamiento y generación autorregresiva se realizan con `YerevaNN/3DMolGen`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (tokenizadores de geometría molecular 3D), las alternativas habituales serían tokenizadores basados en VQ o FSQ estándar y representaciones continuas de coordenadas; no se han incluido cifras comparativas porque no aparecen en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoordToken (`full/`) | 202M | No disponible | MIT | Hugging Face (`yerevann/CoordToken`) |
| CoordToken (`nabla2dft/`) | 202M | No disponible | MIT | Hugging Face (`yerevann/CoordToken`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especializado en quimioinformática 3D: no es un modelo de lenguaje general ni soporta tareas de texto, código o visión.
- Solo tokeniza átomos pesados: los hidrógenos no se representan explícitamente, lo que puede afectar a aplicaciones que requieran geometría con hidrógenos.
- Dependencia de la alineación con SMILES: la entrada debe estar correctamente alineada con la estructura SMILES de la molécula; errores de alineación degradan la reconstrucción.
- Riesgo de pérdida de fidelidad geométrica: aunque el RMSD es bajo (0,051–0,090 Å), existe una pérdida inherente a la cuantización a 12 bits por átomo; para aplicaciones que requieran precisión sub-angstrom estricta conviene validar con PoseBusters u otras comprobaciones.
- Cobertura de datos limitada a las 19 fuentes del corpus y a ∇²DFT: moléculas fuera de esas distribuciones (p. ej. metales, ligandos inusuales, sistemas grandes) pueden reconstruirse peor.
- Licencia MIT: permite uso comercial, pero el aviso de copyright debe mantenerse; el manuscrito asociado está pendiente de publicación.
- El repositorio sustituye al checkpoint legado `FilyaGeikyan/CoordToken/tokenizer.ckpt` de mayo de 2026; hay que asegurarse de usar los checkpoints actuales.
- No se documentan sesgos ni riesgos de alucinación en el sentido lingüístico, pero sí el riesgo de generar geometrías químicamente inválidas si se usa dentro de un modelo autorregresivo sin validación posterior.
- Advertencia de producción: no se han publicado benchmarks de generación de conformeros para la familia MolQwen3D en la información disponible, por lo que su calidad en producción debe validarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/yerevann/CoordToken
- Repositorio de código del tokenizador: https://github.com/YerevaNN/CoordToken
- Repositorio de entrenamiento y generación autorregresiva (`3DMolGen`): https://github.com/YerevaNN/3DMolGen
- Dataset de 189,8M conformeros: https://huggingface.co/datasets/FilyaGeikyan/CoordToken-data
- MolQwen3D-0.6B-Base: https://huggingface.co/yerevann/MolQwen3D-0.6B-Base
- MolQwen3D-1.7B-Base: https://huggingface.co/yerevann/MolQwen3D-1.7B-Base
- MolQwen3D-0.6B-GEOM-DRUGS: https://huggingface.co/yerevann/MolQwen3D-0.6B-GEOM-DRUGS
- MolQwen3D-1.7B-GEOM-DRUGS: https://huggingface.co/yerevann/MolQwen3D-1.7B-GEOM-DRUGS
- Manuscrito asociado (Geikyan, Tarasov, Bedrosian, Abelyan, Khachatrian; YerevaNN): cita arXiv y revista pendientes de publicación en el momento de escribir esta ficha.
