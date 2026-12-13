# Phon-t/looped-nsa-dit

## Resumen

Looped NSA DiT es un modelo de generación de imágenes de tipo Diffusion Transformer (DiT) con formulación de flow matching, desarrollado por el usuario independiente Phon-t. Se trata de un modelo de investigación de aproximadamente 6 millones de parámetros, entrenado desde cero sobre 21.551 caras de anime a resolución 64×64. Su interés técnico reside en la combinación de dos ideas: un esquema de bloques "looped" (dos bloques únicos reutilizados cuatro veces, es decir, ocho pasos efectivos de cómputo con solo dos conjuntos de pesos) y una atención dispersa de estilo Native Sparse Attention (NSA), inspirada en la arquitectura de DeepSeek.

El modelo no compite con generadores de imágenes de gran escala: es un experimento pequeño y acotado que explora cómo reducir parámetros mediante el reciclado de bloques y la atención dispersa sin colapsar el entrenamiento. Se distribuye con pesos en PyTorch (checkpoint EMA y copia fp16) y una exportación ONNX pensada para inferencia en navegador mediante ONNX Runtime.

Por su tamaño (repo de 0,1 GB, ~6M parámetros) y su resolución de salida (64×64), debe entenderse como una pieza educativa o de prototipado, no como un generador de producción. La licencia MIT facilita su reutilización y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching, bloques reciclados (looped) y Native Sparse Attention (NSA) |
| Parametros totales | ~6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de imágenes 64×64; no hay contexto textual documentado) |
| Tipos de cuantizacion | fp32 (checkpoint EMA original), fp16; exportación ONNX |
| Idiomas soportados | no disponible (modelo de imagen sin condicionamiento textual documentado) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer con formulación de rectified flow (flow matching). La configuración concreta es: tamaño de parche 2, dimensión 384, 6 cabezas de atención, 2 bloques únicos repetidos 4 veces (8 bloques efectivos), atención dispersa NSA con tamaño de bloque 4 y top-k 8, normalización AdaLN-Zero, QK-Norm y pesos EMA. La atención NSA selecciona solo las top-k puntuaciones por bloque, lo que reduce el coste cuadrático de la atención a cambio de una aproximación dispersa.

El entrenamiento se realizó desde cero sobre 21.551 caras de anime a 64×64, durante 5.000 pasos con batch de 32, optimizador AdamW y learning rate 3e-4, alcanzando una pérdida final de aproximadamente 0,18. No se documenta el número total de tokens ni el uso de RLHF o DPO (no aplica en un modelo de difusión de este tipo). El muestreo se hace por integración de Euler, con 12–24 pasos como punto óptimo; el autor probó 80 pasos y el resultado era casi idéntico.

## Capacidades

- Generación de imágenes de caras de anime a 64×64 píxeles mediante difusión con flow matching.
- Muestreo eficiente: 12–24 pasos de Euler producen resultados cercanos al óptimo.
- Exportación ONNX para inferencia en navegador con ONNX Runtime.
- Pesos EMA disponibles para mayor estabilidad de muestreo.
- No se documenta soporte de condicionamiento textual, tool calling, agentes ni capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio) más allá de la generación de imagen.

## Casos de uso

- Estudio de atención dispersa: permite reproducir y analizar el efecto de NSA (block size 4, top-k 8) en un transformer de difusión de pequeño tamaño, útil para investigación sobre eficiencia atencional.
- Experimentos de bloques reciclados: sirve para medir cómo afecta reutilizar 2 bloques 4 veces frente a apilar 8 bloques independientes con el mismo presupuesto de parámetros.
- Docencia y divulgación: por su tamaño (~6M parámetros) y su entrenamiento corto (5.000 pasos), es viable entrenarlo o afinarlo en hardware modesto y usarlo como ejemplo didáctico de flow matching.
- Demo web interactiva: la exportación ONNX y el demo en navegador permiten desplegar generación de caras de anime sin backend GPU.
- Prototipado rápido de pipelines de difusión: sirve como banco de pruebas para integrar muestreo Euler, EMA y exportación ONNX antes de escalar a modelos mayores.
- Generación de avatares o sprites de baja resolución: para prototipos de juegos o aplicaciones donde 64×64 y estética painterly sean aceptables.
- Baseline en comparativas de eficiencia: referencia ligera para contrastar coste/calidad frente a DiT estándar con atención densa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la pérdida final de entrenamiento (~0,18) y observaciones cualitativas sobre el número de pasos de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~6M parámetros y salida 64×64, cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32 para los pesos, más activaciones mínimas).
- GPU recomendadas: cualquier GPU moderna; incluso CPU es viable para inferencia puntual. Para lotes grandes, una RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (incluido en navegador vía el demo del autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles de forma medida; el autor indica 12–24 pasos de Euler como configuración óptima, lo que sugiere latencias muy bajas en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped NSA DiT (Phon-t) | ~6M | 64×64 | DiT + flow matching + NSA + bloques reciclados | MIT | Hugging Face, ONNX, demo web |
| DiT (Peebles & Xie, referencia) | ~33M–675M | 256×256 / 512×512 | DiT con atención densa | MIT (código) | Repo oficial |
| Modelos de anime a gran escala (p. ej. familia Stable Diffusion afinada) | cientos de millones a miles de millones | 512×512+ | U-Net / DiT con condicionamiento textual | variables | Hugging Face |

La comparación directa con generadores de anime de gran escala no es significativa por diferencia de escala y resolución; el paralelo más justo es con DiT de referencia en cuanto a familia arquitectónica, donde Looped NSA DiT destaca por su tamaño mínimo y su atención dispersa.

## Limitaciones y advertencias

- Resolución fija de 64×64: la salida es blanda y "painterly"; ojos y bocas aparecen a veces desalineados, según el propio autor.
- Modelo de investigación pequeño: el autor lo describe explícitamente como no apto para producción.
- Sin condicionamiento textual documentado: no se puede dirigir la generación con prompts de texto.
- Dataset acotado (21.551 caras de anime): probable sobreajuste al dominio y escasa diversidad.
- Riesgo de sesgos derivados del dataset de anime (estilización, demografía limitada).
- Entrenamiento corto (5.000 pasos): la calidad está lejos de modelos con entrenamiento extensivo.
- Licencia MIT: permite uso comercial, pero sin garantías; conviene revisar la procedencia del dataset de entrenamiento antes de un uso comercial.
- No se documentan idiomas ni capacidades multilingües (no aplica a la generación de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/Phon-t/looped-nsa-dit
- Repositorio GitHub: https://github.com/phon-t/looped-nsa-dit
- Demo en navegador: https://phon-t.github.io/looped-nsa-dit/
