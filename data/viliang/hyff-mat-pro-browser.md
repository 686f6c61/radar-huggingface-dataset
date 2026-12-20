# viliang/hyff-mat-pro-browser

## Resumen

HyFF mat-pro browser es una conversión a ONNX del modelo HyFF mat-pro, un potencial interatómico aprendido por máquina (machine-learned interatomic potential, MLIP) desarrollado por el equipo Hyra de Tencent Hunyuan para materiales inorgánicos. El modelo calcula energía, fuerzas y tensión (stress) de una celda periódica formada por cualquier elemento entre el hidrógeno y el plutonio, sustituyendo a la DFT en tareas de relajación estructural.

Esta versión concreta está empaquetada para ejecutarse íntegramente en un navegador web mediante ONNX Runtime Web, con backend WebAssembly o WebGPU. El repositorio contiene 16 subgrafos ONNX encadenados y un fichero de pesos externo de 96.953.808 bytes dividido en 28 partes. Es la conversión que alimenta la opción HyFF de CASM Studio, que relaja estructuras de expansión de cúmulos en el propio navegador del visitante.

La relevancia de esta ficha radica en que permite ejecutar un MLIP de precisión DFT-like sin instalar nada, sin GPU dedicada y sin enviar datos a un servidor, lo que abre el uso de potenciales interatómicos en herramientas educativas, visores web y flujos de precribado de materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de potencial interatomico (MLIP) exportada como 16 subgrafos ONNX encadenados; incluye topologia reciproca de Ewald |
| Parametros totales | No disponible de forma explicita; el fichero de pesos externo ocupa 96.953.808 bytes (aproximadamente 97 MB en float32, equivalente a unos 24 millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el modelo opera sobre celdas periodicas con lista de vecinos a 6 A |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | No aplica (modelo de fisica computacional, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`hyff_wd.onnx.data`, 28 partes `.bin.00` a `.bin.27`) y grafo en `hyff-mat-pro-graphs.bin` |

## Arquitectura y entrenamiento

El modelo original HyFF mat-pro es un potencial interatómico aprendido por máquina que predice energía total, fuerzas atómicas y tensor de tensión de una celda periódica. La conversión a ONNX descompone la inferencia en 16 subgrafos secuenciales: el primero recibe las posiciones atómicas (n×3, en Å, float32), los números atómicos (n, int64), la matriz de celda (3×3, en Å), la lista de pares vecinos a 6 Å con sus desplazamientos periódicos (`unit_shifts`) y los mapas de gather (`src_inv`, `dst_inv`), además de la topología recíproca de Ewald (`modes`, `basis`). Cada subgrafo alimenta al siguiente y el último devuelve `energy` (eV), `forces` (eV/Å) y `stress` (3×3, eV/Å³, con signo ASE).

El modelo original fue entrenado por el equipo Hyra de Tencent Hunyuan sobre los conjuntos de datos OMat24, MPtrj, sAlex y MDR Phonon PBE. La model card no detalla el número de tokens ni la composición exacta del dataset más allá de esa enumeración, ni menciona si hubo etapas de ajuste fino con RLHF o DPO (no aplica en un MLIP). La innovación técnica destacable de esta conversión es la partición en subgrafos y en 28 fragmentos de pesos para permitir la carga progresiva en el navegador, junto con la verificación mediante SHA-256 de ambos artefactos.

## Capacidades

- Predicción de energía total de una celda periódica en electronvoltios (eV).
- Cálculo de fuerzas atómicas en eV/Å para cada átomo de la celda.
- Cálculo del tensor de tensión (stress) 3×3 en eV/Å³ con convención de signo ASE.
- Cobertura de elementos desde el hidrógeno (Z=1) hasta el plutonio (Z=94).
- Ejecución en navegador mediante ONNX Runtime Web con backend WebAssembly (CPU) o WebGPU.
- Inferencia sobre celdas periódicas con lista de vecinos construida a 6 Å.
- Soporte de topología recíproca de Ewald para interacciones electrostáticas de largo alcance.
- No dispone de tool calling, generación de texto, visión, audio ni capacidades de agente, al no ser un modelo de lenguaje.

## Casos de uso

- Relajación estructural en el navegador: CASM Studio emplea esta conversión para relajar estructuras de expansión de cúmulos en el propio navegador del visitante en lugar de recurrir a DFT, lo que elimina la necesidad de infraestructura de cálculo y reduce el tiempo de iteración a segundos.
- Precribado de materiales en herramientas web educativas: un estudiante o investigador puede cargar una estructura cristalina y obtener energía, fuerzas y tensión sin instalar Python ni compilar código, gracias a la ejecución vía WebAssembly.
- Evaluación rápida de candidatos en expansión de cúmulos: el modelo permite descartar configuraciones de alta energía antes de lanzar cálculos DFT costosos, usando las fuerzas y tensiones predichas como criterio de filtrado.
- Cálculo de propiedades fonónicas aproximadas: al disponer de fuerzas y tensiones consistentes con PBE (el entrenamiento incluye MDR Phonon PBE), puede alimentar cálculos de desplazamientos finitos en pipelines de cribado de estabilidad dinámica.
- Integración en visores y cuadernos interactivos: al ejecutarse en WebGPU, se puede incrustar en aplicaciones de visualización cristalográfica que actualicen fuerzas en tiempo real al mover átomos.
- Validación cruzada de potenciales: investigadores que ya usan el modelo PyTorch original pueden verificar la consistencia de la conversión ONNX (la model card reporta coincidencia dentro de 1e-4 meV/atom en energía y 2e-6 eV/Å en fuerza sobre celdas de 4 y 32 átomos).
- Docencia de mecánica computacional: permite ilustrar el concepto de potencial interatómico y relajación estructural sin requerir clústeres ni licencias de software propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento reportada es la fidelidad de la conversión frente al modelo PyTorch original: sobre celdas de prueba de 4 y 32 átomos, las salidas del navegador coinciden con el modelo original dentro de 1e-4 meV/atom en energía y 2e-6 eV/Å en fuerza, tanto en CPU (WebAssembly) como en un dispositivo WebGPU por software.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos ocupan aproximadamente 97 MB en float32 y se cargan en memoria del navegador. En WebGPU se requiere un dispositivo con soporte de compute shaders; en WebAssembly basta memoria RAM del sistema.
- GPU recomendadas: cualquier GPU con WebGPU habilitado (Chrome, Edge o Firefox recientes). No se requiere A100, H100 ni RTX 4090; el modelo está diseñado para ejecutarse en hardware de consumo e incluso en CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de pesos inferior a 100 MB.
- Opciones de despliegue: ONNX Runtime Web (WebAssembly o WebGPU) en navegador; también puede ejecutarse con ONNX Runtime en Python, C++ o Node.js cargando los 16 subgrafos y el fichero de pesos externo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card solo indica que la inferencia se ejecuta en CPU y en WebGPU por software sin cuantificar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyFF mat-pro browser (esta ficha) | ~24 M (pesos de ~97 MB en float32) | Celdas periodicas, elementos H a Pu, vecinos a 6 A | Apache-2.0 | ONNX en navegador (Hugging Face) |
| HyFF mat-pro original (Tencent Hunyuan) | No disponible | Mismo alcance que la conversion | Apache-2.0 | PyTorch, repositorio Tencent-Hunyuan/Hyra-results |
| Otros MLIP (p. ej. MACE, CHGNet, M3GNet) | No disponible en la informacion proporcionada | Celdas periodicas, subconjuntos de elementos | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto ni rendimiento numérico con alternativas concretas. La comparación más directa es con el propio HyFF mat-pro original en PyTorch, del que esta conversión es funcionalmente equivalente salvo por el formato y el backend de ejecución.

## Limitaciones y advertencias

- Es una conversión no oficial: la model card indica explícitamente que se trata de una conversión no oficial y remite al fichero NOTICE para ver qué se cambió respecto al modelo original.
- Dependencia de la construcción de la lista de vecinos: el primer subgrafo espera `src`, `dst`, `unit_shifts`, `src_inv`, `dst_inv`, `modes` y `basis` construidos exactamente como lo hacen `hyff.graph.neighbor_pairs` y `build_reciprocal_topology`; cualquier discrepancia en el orden o en el radio de corte (6 Å) produce resultados incorrectos.
- Nombres de ficheros externos: cada subgrafo referencia los pesos como `hyff_wd.onnx.data`, por lo que es obligatorio pasar los bytes unidos bajo ese nombre; no hacerlo provoca fallo de carga.
- Integridad de los fragmentos: los 28 fragmentos de pesos deben unirse en orden y verificarse contra el SHA-256 `e891106357c4f30629c7882a55f01e65af8c07f1c4a28d331a7eeec60c02b74e`; el grafo contra `e6e40d0989e012c057c21ec4502fa85923f29cc010bb051b4977fc9a5545ba17`.
- Cobertura elemental: el modelo cubre de H a Pu; elementos transuránicos o condiciones fuera del dominio de entrenamiento (OMat24, MPtrj, sAlex, MDR Phonon PBE) pueden degradar la precisión.
- Sin datos de sesgo ni de alucinación en el sentido de modelos de lenguaje; el riesgo equivalente es la extrapolación fuera de la distribución de entrenamiento, no cuantificada en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; debe revisarse el NOTICE para cumplir con los requisitos de la conversión.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria extensa de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viliang/hyff-mat-pro-browser
- Repositorio original de HyFF (Tencent Hunyuan): https://github.com/Tencent-Hunyuan/Hyra-results
- Informe técnico citado: Hyra Team, "HyFF: Atomic Foundation Models on the Speed–Accuracy Frontier", technical report, 2026 (sin URL directa en la información proporcionada)
