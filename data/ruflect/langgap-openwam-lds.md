# RuFlect/LangGap-OpenWAM-LDS

## Resumen

LangGap-OpenWAM-LDS es un modelo de política robótica (policy) especializado en manipulación visomotora, desarrollado por RuFlect sobre la base de OpenWAM-Alpha-Sim-LIBERO. Se trata de un ajuste fino supervisado con Linear Decodability Supervision (LDS), una técnica que busca mejorar el seguimiento de instrucciones en modelos de acción-mundo (World Action Models, WAM). El checkpoint liberado corresponde al paso de entrenamiento 2325 y es la política "all-train" empleada en la evaluación principal del benchmark del paper asociado.

El modelo se distribuye como un directorio de checkpoint compatible con el cargador de la implementación upstream OpenWAM, con pesos en formato safetensors en BF16. El repositorio ocupa 24,8 GB e incluye 2089 tensores de arquitectura original, de los cuales 1651 han sido entrenados y 438 corresponden a componentes congelados (VAE y codificador de texto) heredados de la base LIBERO. Los cabezales auxiliares de LDS se descartan en inferencia, por lo que el modelo final opera con la arquitectura estándar de OpenWAM.

Es relevante para investigadores en robótica y aprendizaje por imitación que necesiten reproducir resultados del paper "Beyond Linear Decodability" o experimentar con políticas que incorporan supervisión de decodificabilidad lineal. No es un modelo de lenguaje general ni un asistente conversacional: su dominio es la generación de acciones motoras a partir de observaciones visuales e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World Action Model (OpenWAM) derivado de Wan2.2-TI2V-5B, con cabezales auxiliares LDS descartados en inferencia |
| Parametros totales | no disponible (arquitectura base de 5B segun Wan2.2-TI2V-5B, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos liberados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con config.yaml, tokenizer y normalization_stats.npy |

## Arquitectura y entrenamiento

El modelo parte de OpenWAM-Alpha-Sim-LIBERO, una política de acción-mundo construida sobre el backbone de Wan2.2-TI2V-5B (modelo de difusión vídeo-texto-imagen de 5B parámetros). La arquitectura incluye 2089 tensores originales, de los cuales 438 (VAE y codificador de texto) permanecen congelados desde la base LIBERO y 1651 han sido entrenados. El ajuste fino incorpora Linear Decodability Supervision (LDS), una señal auxiliar que entrena cabezales lineales para predecir la instrucción a partir de representaciones internas, con el objetivo de mejorar el seguimiento de instrucciones. Estos cabezales se descartan en inferencia.

El entrenamiento corresponde al paso 2325 y utiliza todas las escenas de supervisión de localización disponibles (no es un split de escenas retenidas). No se especifican en la información proporcionada el número de tokens, la composición exacta del dataset, ni si hubo RLHF o DPO. La liberación no incluye estado del optimizador ni cachés de entrenamiento, solo parámetros de inferencia y ficheros de verificación (SHA256SUMS, model-release.json).

## Capacidades

- Generación de acciones motoras para manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Seguimiento de instrucciones mejorado mediante supervisión LDS, orientado a tareas de manipulación en entornos simulados tipo LIBERO.
- Operación como política de control en bucle cerrado dentro de pipelines de evaluación OpenWAM.
- Compatibilidad con el cargador de checkpoints de la implementación upstream OpenWAM.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Reproducción de benchmarks del paper: cargar el checkpoint con el loader de OpenWAM y ejecutar la evaluación principal del paper "Beyond Linear Decodability" para verificar los resultados publicados.
- Investigación en supervisión de decodificabilidad: comparar esta política (con LDS) frente a la base sin LDS para aislar el efecto de la señal auxiliar en el seguimiento de instrucciones.
- Manipulación robótica en simulación LIBERO: desplegar la política en tareas de manipulación simuladas para las que fue entrenada, usando las observaciones visuales y la instrucción como entrada.
- Estudio de transferencia de instrucciones: analizar cómo varía el rendimiento al reformular instrucciones, dado el objetivo del paper de mejorar el instruction following.
- Línea base para ajustes finos posteriores: usar el checkpoint como punto de partida para entrenar variantes con nuevos datasets o señales de supervisión.
- Validación de pipelines de inferencia: servir como referencia para comprobar la correcta integración del loader, tokenizer y normalization_stats en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 24,8 GB en BF16, por lo que la inferencia requiere al menos ese orden de magnitud de memoria, más overhead de activaciones y del VAE/codificador de texto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se requiere una GPU de clase profesional (A100/H100) o varias consumer de gama alta.
- ¿Cabe en consumer GPU? No disponible con certeza; 24,8 GB en BF16 excede la VRAM de la mayoría de GPUs consumer, salvo configuraciones con suficiente memoria o cuantización (no documentada).
- Opciones de despliegue: cargador de checkpoints de OpenWAM (implementación upstream); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LangGap-OpenWAM-LDS | no disponible (base 5B) | no disponible | no disponible | Apache 2.0 | Hugging Face (21 descargas) |
| OpenWAM-Alpha-Sim-LIBERO (base) | no disponible (base 5B) | no disponible | no disponible | no disponible | Hugging Face |
| Wan2.2-TI2V-5B (backbone) | 5B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de política robótica, no un LLM general: no debe usarse para generación de texto, código o conversación.
- Entrenado con todas las escenas de supervisión disponibles; no representa un split de escenas retenidas, por lo que su generalización a escenas no vistas no está garantizada por este release.
- Requiere descargar por separado los assets congelados de Wan-AI/Wan2.2-TI2V-5B y configurar ambas rutas en config.yaml; sin ellos el checkpoint no es utilizable.
- Depende de la implementación upstream OpenWAM; no hay soporte documentado para runtimes de inferencia estándar.
- Los cabezales LDS se descartan en inferencia: el modelo final no expone la señal auxiliar.
- Sesgos conocidos, riesgo de alucinación en el sentido lingüístico y limitaciones idiomáticas: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los assets de Wan2.2 y de la base LIBERO.
- Verificar integridad con SHA256SUMS y model-release.json antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuFlect/LangGap-OpenWAM-LDS
- Modelo base: https://huggingface.co/OpenWAM/OpenWAM-Alpha-Sim-LIBERO
- Assets congelados (Wan2.2-TI2V-5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Implementación upstream OpenWAM: https://github.com/OpenWAM-Official/OpenWAM
- Código LDS: https://github.com/RuFlect-Intelligence/Linear-Decodability-Supervision
- Paper: https://arxiv.org/abs/2611.27401
