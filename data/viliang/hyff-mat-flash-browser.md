# viliang/hyff-mat-flash-browser

## Resumen

HyFF mat-flash es un potencial interatómico de aprendizaje automático (machine-learned interatomic potential, MLIP) para materiales inorgánicos, desarrollado por el equipo Hyra de Tencent Hunyuan. Este repositorio de viliang contiene una conversión no oficial a ONNX del modelo original, preparada para ejecutarse directamente en un navegador web mediante ONNX Runtime Web sobre WebAssembly. El modelo calcula energía, fuerzas y tensor de tensiones de una celda periódica formada por cualquier combinación de elementos desde el hidrógeno hasta el plutonio.

La relevancia de esta variante radica en su despliegue ligero: es la opción rápida de las relajaciones HyFF de CASM Studio, unas veinte veces más rápida por paso en el navegador que la variante mat-pro, a costa de menor precisión (F1 de 0,843 y MAE de 28 meV/átomo en WBM de Matbench Discovery, frente a 0,941 y 16 meV/átomo de mat-pro). El modelo pesa aproximadamente 11,87 MB en pesos externos, lo que lo hace viable para inferencia en cliente sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para potencial interatómico (grafo con lista de vecinos por radio de 6 Å); detalles internos no disponibles |
| Parametros totales | 11.873.840 bytes de pesos externos (número exacto de parámetros no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de grafos atómicos, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en float32 según la descripción de entradas) |
| Idiomas soportados | No aplica (modelo de ciencias de materiales) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo `hyff-mat-flash-graphs.bin` + pesos externos `hyff-mat-flash-weights.bin.00` a `.03`, que deben unirse en orden como `flash_wd.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es un potencial interatómico de aprendizaje automático que opera sobre grafos de átomos con vecindad definida por un radio de corte de 6 Å. La entrada consiste en posiciones atómicas (n×3 en Å, float32), números atómicos (n, int64), matriz de celda (3×3 en Å, float32), lista de aristas periódicas (`src`, `dst` en int64 y `unit_shifts` en int32, construida igual que `hyff.graph.radius_edges`) y mapas de agregación (`src_inv`, `dst_inv`). La salida son energía (eV), fuerzas (eV/Å) y tensor de tensiones (3×3 en eV/Å³ con convención ASE). mat-flash no incluye término de largo alcance, por lo que no requiere topología recíproca.

Según la model card, el modelo original fue entrenado con datos de OMat24, MPtrj, sAlex y MDR Phonon PBE. La conversión a ONNX mantiene una correspondencia numérica con el modelo PyTorch original: en celdas de prueba de oro-plata de 32 átomos, las salidas coinciden dentro de 5e-4 meV/átomo en energía y aproximadamente 1e-6 de la fuerza máxima, tanto en ejecución nativa como en el navegador (WebAssembly). Los detalles de la arquitectura interna (capas, mecanismo de atención o message passing) no están disponibles en la información proporcionada.

## Capacidades

- Cálculo de energía total de una celda periódica en eV.
- Cálculo de fuerzas atómicas en eV/Å.
- Cálculo del tensor de tensiones 3×3 en eV/Å³ (convención ASE).
- Soporte para cualquier combinación de elementos desde hidrógeno hasta plutonio.
- Ejecución en navegador mediante ONNX Runtime Web sobre WebAssembly.
- Ejecución nativa mediante ONNX Runtime.
- No dispone de término de largo alcance (no apto para sistemas donde la electrostática de largo alcance sea dominante).
- No dispone de capacidades de generación de texto, visión, tool calling ni agentes.

## Casos de uso

- Relajación estructural interactiva en navegador: CASM Studio utiliza mat-flash como opción rápida para relajar celdas periódicas directamente en el cliente, sin enviar estructuras a un servidor, gracias a su tamaño de ~11,87 MB y a su velocidad aproximada de veinte veces la de mat-pro por paso.
- Exploración preliminar de materiales en web: investigadores pueden evaluar rápidamente energías y fuerzas de candidatos inorgánicos antes de lanzar cálculos DFT más costosos, usando el modelo como filtro de primer nivel.
- Cribado de alto rendimiento en cliente: al ejecutarse en WebAssembly, permite procesar lotes de estructuras en el navegador del usuario, útil para demostraciones educativas o herramientas de acceso público sin infraestructura de GPU.
- Integración en pipelines de simulación con ASE: las salidas en convenciones ASE (energía, fuerzas, stress) permiten conectar el modelo con herramientas existentes de dinámica molecular o minimización de energía.
- Cálculo de propiedades mecánicas aproximadas: el tensor de tensiones permite estimar respuestas elásticas de celdas periódicas en estudios exploratorios donde la precisión de mat-pro no sea imprescindible.
- Docencia y divulgación en ciencias de materiales: la ejecución en navegador facilita demostraciones interactivas de potenciales interatómicos sin requerir instalación de entornos Python ni GPU.

## Benchmarks y rendimiento

Datos de Matbench Discovery (WBM) citados en la model card para el modelo original:

| Metrica | mat-flash | mat-pro |
|---|---|---|
| WBM F1 | 0,843 | 0,941 |
| WBM MAE (meV/atom) | 28 | 16 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa ~11,87 MB en pesos, por lo que cabe holgadamente en memoria de cualquier dispositivo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en navegador vía WebAssembly.
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (nativo) y ONNX Runtime Web sobre WebAssembly en navegador.
- Latencia y throughput: no disponibles en cifras absolutas; la model card indica que es aproximadamente veinte veces más rápido por paso en el navegador que mat-pro.
- Verificación de integridad: SHA-256 del grafo `4b05ea73a0e5ac05e82ad2fee986451d336e21c7d64349365e4c0929c112f568`; SHA-256 de los pesos unidos `ca3ba373e5f353b9e586a1e54263356873e7831bb4a20613f710303c5ccf9cc7`.

## Comparativa con modelos similares

| Modelo | Parametros | Precision (WBM F1 / MAE) | Despliegue | Licencia |
|---|---|---|---|---|
| HyFF mat-flash (ONNX browser) | ~11,87 MB de pesos | 0,843 / 28 meV/atom | Navegador (WASM), ONNX Runtime | Apache-2.0 |
| HyFF mat-pro (ONNX browser) | No disponible | 0,941 / 16 meV/atom | Navegador (WASM), ONNX Runtime | Apache-2.0 |
| HyFF original (PyTorch) | No disponible | Según reporte HyFF 2026 | Python / PyTorch | Apache-2.0 |

## Limitaciones y advertencias

- Menor precisión que mat-pro: F1 de 0,843 frente a 0,941 y MAE de 28 frente a 16 meV/átomo en WBM; no apto para cálculos donde se requiera alta fidelidad.
- Sin término de largo alcance: no modela interacciones electrostáticas de largo alcance, lo que limita su uso en sistemas iónicos o polarizados.
- Conversión no oficial: el repositorio es una conversión de viliang, no del equipo Hyra; el archivo NOTICE detalla los cambios realizados.
- Los pesos están divididos en cuatro partes que deben unirse en orden y verificarse con SHA-256 antes de su uso; un ensamblado incorrecto produce fallos silenciosos o errores de carga.
- El grafo espera los pesos externos bajo el nombre `flash_wd.onnx.data`; es necesario respetar esa convención.
- No se han publicado datos sobre sesgos, dominios fuera de materiales inorgánicos ni comportamiento en elementos más allá del plutonio.
- El pipeline no está definido en Hugging Face y el repositorio no registra descargas ni likes, por lo que no hay validación comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/viliang/hyff-mat-flash-browser
- Variante mat-pro: https://huggingface.co/viliang/hyff-mat-pro-browser
- Código y pesos originales (Tencent Hunyuan Hyra): https://github.com/Tencent-Hunyuan/Hyra-results
- Informe técnico de referencia: HyFF: Atomic Foundation Models on the Speed–Accuracy Frontier, Hyra Team, 2026 (enlace no disponible)
