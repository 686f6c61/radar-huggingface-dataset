# Warvstar/SOMA-WebGPU-Motion

## Resumen

SOMA-WebGPU-Motion es un repositorio de distribución de checkpoints compactos para SOMA, una aplicación de animación que ejecuta modelos de generación de movimiento directamente en el navegador mediante WebGPU. Lo publica el usuario Warvstar y no contiene pesos entrenados desde cero, sino recomprimidos y empaquetados a partir de dos modelos de NVIDIA: ARDY-Core-RP-20FPS-Horizon8 (texto a movimiento a 20 FPS) y MotionBricks (transiciones de pose guiadas).

El repositorio resuelve un problema de despliegue: transportar modelos de movimiento de gran tamaño a un entorno web sin servidor de inferencia dedicado. Para ello aplica un transporte que reordena los bits del checkpoint compacto y lo comprime con gzip; tras la descompresión, SOMA verifica cada fichero reconstruido contra el SHA-256 del checkpoint compacto original. El autor afirma que los 628.191.396 bytes de red y shards reproducen exactamente esos checkpoints.

Es relevante para desarrolladores que quieran integrar generación de movimiento en herramientas de animación basadas en navegador sin depender de infraestructura GPU propia. El tamaño total del repositorio es de 0,6 GB y cada ZIP de descarga ronda los 285 MB. No se trata de un modelo de lenguaje: no hay parámetros de transformer ni ventana de contexto en el sentido habitual, sino redes de generación de movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de generación de movimiento (texto a movimiento y transiciones de pose guiadas); arquitectura interna no disponible |
| Parametros totales | no disponible (el repo declara 628.191.396 bytes de red y shards, no un recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 con matrices grandes en FP16 y parámetros pequeños en FP32 (ARDY Core H8); Q12 en bloques de 64 con escalas FP32 (MotionBricks SOMA) |
| Idiomas soportados | no disponible (la entrada es texto para el motor ARDY; idiomas no declarados) |
| Licencia | nvidia-open-model-agreement (etiquetada como "other" en los tags de Hugging Face) |
| Formato de pesos | ZIP con transporte propietario "wire" (bits reordenados y gzip); pesos en FP16/FP32 y Q12 tras la reconstrucción |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna de los modelos subyacentes en la documentación proporcionada. Lo que sí se detalla es el pipeline de empaquetado: los checkpoints compactos de NVIDIA se transforman mediante un transporte que reordena los bits y aplica gzip, generando ZIPs de unos 285 MB. SOMA descomprime, reconstruye los ficheros y valida cada uno contra el digest SHA-256 del checkpoint compacto existente.

Los scripts de build del repositorio identifican las revisiones exactas del código fuente de NVIDIA y reproducen los ficheros compactos; el manifiesto de descargas registra el tamaño y el SHA-256 de cada ZIP. MotionBricks Q12 ya parte de una cuantización respecto a la release original de NVIDIA en FP32. Para texto personalizado sin embedding coincidente, ARDY requiere su codificador de texto separado. No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de movimiento a partir de texto (text to motion) a 20 FPS con el motor ARDY Core Horizon 8.
- Transiciones de movimiento guiadas por pose con MotionBricks SOMA.
- Ejecución en navegador mediante WebGPU, sin servidor de inferencia dedicado.
- Descarga de checkpoints desde la propia interfaz de SOMA (Animate → Prompt → Model files → Compact release).
- Uso offline mediante carga de ZIP en "Compact model ZIP".
- Verificación de integridad por SHA-256 de cada fichero reconstruido.
- Codificador de texto separado para entradas de texto personalizadas en ARDY.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Animación en herramientas web: un estudio integra SOMA en su editor y genera movimientos a partir de prompts de texto sin instalar GPUs en servidor, aprovechando la ejecución WebGPU en el navegador del animador.
- Prototipado rápido de secuencias: el equipo de previsualización produce clips de movimiento a 20 FPS para validar blocking antes de pasar a animación final.
- Transiciones entre poses: se usa MotionBricks para interpolar entre poses clave definidas por el animador y generar transiciones coherentes en tiempo real.
- Demos interactivas en web: un sitio de producto embebe SOMA para que los visitantes generen movimientos de un personaje con un prompt, sin backend de inferencia.
- Distribución offline en entornos sin red: el equipo descarga el ZIP y lo carga en SOMA en máquinas de estudio aisladas, con verificación de integridad incluida.
- Reproducibilidad de pipelines: los scripts de build y el manifiesto de descargas permiten reconstruir los checkpoints exactos y auditar su SHA-256 en un flujo de CI interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en el navegador vía WebGPU, por lo que la memoria depende de la GPU del cliente.
- GPU recomendadas: no disponible; se requiere un navegador con soporte WebGPU y una GPU compatible, pero no se especifican modelos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los checkpoints (unos 285 MB por ZIP), aunque no se confirma en la documentación.
- Opciones de despliegue: aplicación SOMA en navegador (WebGPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el motor ARDY declara 20 FPS como tasa de generación de movimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOMA-WebGPU-Motion (este repo) | Empaquetado de modelos de movimiento para WebGPU | 0,6 GB de repo; ZIPs de ~285 MB | no disponible | nvidia-open-model-agreement | Hugging Face |
| nvidia/ARDY-Core-RP-20FPS-Horizon8 | Texto a movimiento, 20 FPS | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| nvidia/MotionBricks | Transiciones de pose guiadas | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts conversacionales, tool calling ni razonamiento multi-paso.
- La licencia es nvidia-open-model-agreement, no una licencia open source estándar; conviene revisar los términos antes de uso comercial.
- El repositorio no incluye pesos entrenados originales, sino un transporte recomprimido; la validez depende de la integridad SHA-256 y de los scripts de build.
- Para texto personalizado sin embedding coincidente se necesita el codificador de texto separado de ARDY, lo que añade una dependencia externa.
- La ejecución depende de WebGPU y de la GPU del cliente; el rendimiento real puede variar y no está documentado.
- No se declaran idiomas soportados ni sesgos conocidos; no hay información sobre alucinación o límites de contexto.
- El número de descargas es 0 y el repo es muy reciente (creado y actualizado el 2026-12-08), por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Warvstar/SOMA-WebGPU-Motion
- Aplicación SOMA: https://soma-head-lab.api.stigmerg.com/
- Scripts de build: https://huggingface.co/Warvstar/SOMA-WebGPU-Motion/tree/main/build
- Manifiesto de descargas: https://huggingface.co/Warvstar/SOMA-WebGPU-Motion/blob/main/downloads.json
- Licencias de NVIDIA: https://huggingface.co/Warvstar/SOMA-WebGPU-Motion/tree/main/licenses
- Modelo base ARDY: https://huggingface.co/nvidia/ARDY-Core-RP-20FPS-Horizon8
- Modelo base MotionBricks: https://huggingface.co/nvidia/MotionBricks
