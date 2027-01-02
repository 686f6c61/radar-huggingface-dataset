# nvidia/ASTER

## Resumen

ASTER es un simulador de mundo en vídeo de 8B parámetros desarrollado por NVIDIA Cosmos Lab, afinado a partir de Cosmos 3 (nvidia/Cosmos3-Nano). Representa las acciones como trayectorias 3D de puntos sobre el cuerpo controlado (mano, gripper, herramienta) y, a partir de un primer fotograma, una descripción textual, esas trayectorias y la geometría de cámara, genera el vídeo futuro prediciendo cómo responde la escena.

El modelo resuelve el problema de la simulación de interacciones físicas controlables para IA física y robótica: en lugar de generar vídeo genérico, permite especificar el movimiento del agente y obtener la dinámica resultante (pines de bolos dispersándose, un gripper manipulando un plátano, manos lavando platos). Es relevante porque combina acciones en espacio de mundo con dinámicas de vídeo aprendidas, un punto del espacio de diseño de simuladores de mundo poco cubierto.

El checkpoint BF16 contiene 14,55B parámetros (29,1 GB) repartidos entre el transformer de vídeo de 8B, una torre de texto congelada y módulos de movimiento y cámara. El repositorio completo ocupa 126,9 GB y se publica bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vídeo (Cosmos 3) con módulos de movimiento y cámara; torre de texto congelada; VAE Wan 2.2 |
| Parametros totales | 14,55B (8B transformer de vídeo + torre de texto + módulos de movimiento y cámara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (BF16); VAE externo en .pth (Wan2.2_VAE.pth) |

## Arquitectura y entrenamiento

ASTER se construye sobre Cosmos 3 y añade una vía de control de movimiento. Para cada punto de la trayectoria, muestrea su apariencia en el primer fotograma y la transporta a lo largo del camino indicado; combina estas características con rayos de cámara y las suma a los tokens del vídeo futuro antes del primer bloque del transformer. La torre de texto y el VAE de Wan 2.2 permanecen congelados durante el entrenamiento.

El modelo acepta cinco formas de especificar el movimiento (cinemática de robot, retargeting de movimiento humano, scripts, arrastre de puntos y trayectorias extraídas de vídeo), todas ellas convertidas a los mismos inputs de puntos y cámara. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de vídeo imagen-a-vídeo condicionada por trayectorias 3D de puntos y geometría de cámara.
- Control de movimiento de manos humanas, grippers robóticos, humanoides y herramientas.
- Simulación de dinámicas físicas de la escena (colisiones, dispersión de objetos, manipulación).
- Condicionamiento textual mediante descripción (caption) del escenario.
- Cinco interfaces de entrada de movimiento: cinemática de robot, retargeting humano, scripts, arrastre de puntos y trayectorias de vídeo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Planificación y validación de agarres robóticos: dado un primer fotograma con un gripper, se aporta la trayectoria cinemática del robot y se simula el resultado de la manipulación antes de ejecutarla en hardware real.
- Entrenamiento de políticas para IA física: generar vídeos de interacción etiquetados con trayectorias para aumentar datos de demostración en pipelines de imitación o world models.
- Evaluación de retargeting de movimiento humano: convertir el movimiento de una persona a una trayectoria y simular cómo responde la escena antes de trasladarlo a un humanoide.
- Prototipado de herramientas de edición de vídeo con control de movimiento: arrastrar un punto sobre una foto y obtener el vídeo resultante con control de cámara.
- Simulación de escenarios de física cotidiana para investigación (bolos, paracaidismo, lavado de platos) que permiten estudiar qué comprende el modelo de la dinámica.
- Generación controlada de contenido para animación: trayectorias de puntos y cámara guían el resultado para escenas de producción.
- Demostraciones interactivas en ZeroGPU: integración en Spaces comunitarios para experimentar con el modelo subiendo una foto y marcando una trayectoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 29,1 GB por lo que necesita una GPU de al menos 32-40 GB en BF16; la referencia de NVIDIA usa una GPU de 80 GB.
- GPU recomendadas: NVIDIA A100 (80 GB), H100 (80 GB). No se desglosa el requisito exacto por componente en la información disponible.
- Cabe en GPU de consumo: no disponible; en BF16 difícilmente cabe en RTX 4090 (24 GB) si el uso completo requiere cargar el transformer de 8B más la torre de texto y la vía de movimiento; no se reportan configuraciones en FP8/int4.
- Opciones de despliegue: descarga con `hf download` de `aster-8b/model*.safetensors*` más `Wan2.2_VAE.pth`; el repositorio y la demo usan un pipeline de inferencia propio. vLLM, llama.cpp, Ollama y TGI no aparecen en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| ASTER (NVIDIA) | 14,55B totales (8B vídeo) | No disponible | No publicado | OpenMDW-1.1 |
| Cosmos3-Nano (NVIDIA) | No disponible | No disponible | No disponible | No disponible |
| Wan 2.2 (VAE base) | VAE de 5B | No disponible | No disponible | No disponible |

Comparativa con alternativas de la misma categoría (world models de vídeo con control de movimiento): no disponible en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre datos de Cosmos 3 hereda los sesgos de sus datos.
- Riesgo de alucinación física: al predecir el futuro visualmente puede producir dinámicas plausibles pero físicamente incoherentes en interacciones complejas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Licencia OpenMDW-1.1: conviene revisar sus términos para uso comercial y redistribución antes de integrarlo en producción.
- Caveats de producción: depende de un VAE externo (Wan 2.2 VAE con revisión específica), lo que añade un requisito de descarga y compatibilidad; el requisito de hardware de referencia es de 80 GB.
- El repositorio es grande (126,9 GB) y contiene checkpoints de varios pesos; descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/ASTER
- Pesos (aster-8b): https://huggingface.co/nvidia/ASTER/tree/main/aster-8b
- Licencia: https://huggingface.co/nvidia/ASTER/blob/main/LICENSE
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- VAE externo: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Demo comunitaria: https://huggingface.co/spaces/hugging-apps/aster-video-world-simulator
- Proyecto: https://research.nvidia.com/labs/cosmos-lab/aster/
- Paper (arXiv:2612.49319): https://arxiv.org/abs/2612.49319
- Blog técnico: https://haoyangli16.github.io/blog/aster/
