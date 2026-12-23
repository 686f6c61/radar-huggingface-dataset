# Thox-ai/thox-device-models

## Resumen

Thox-ai/thox-device-models es una colección canónica en Hugging Face de la familia THOX Device Models, desarrollada por THOX.ai LLC. Agrupa modelos de lenguaje compactos, modelos ternarios BitNet, modelos de tool calling, clasificadores embebidos y despliegues GGUF diseñados para ejecutarse en hardware muy restringido, desde dispositivos embebidos hasta Apple Silicon y nodos de escritorio THOX. El objetivo declarado es el procesamiento local-first: el cómputo se acerca a los datos del usuario en lugar de enviar los datos al cómputo.

La colección cubre un rango amplio de tamaños: desde modelos de rol de 9M y 16M parámetros (ThoxKey-9M-role, ThoxAir-16M-role, ThoxClip-9M-role, ThoxMini-125M-role) hasta modelos de host de 3B, 7B y 12B (ThoxMini-3B, ThoxGlobal-7B, ThoxForge-7B, ThoxNova-12B Core/Agent), pasando por modelos de borde de 135M, 350M, 0.5B y 0.8B (ThoxNano-135M, ThoxFlux-350M, ThoxEdge-0.5B, ThoxEdge-0.8B). Incluye además ThoxNeedle-Micro, especializado en function calling on-device, y ThoxMesh-Head-C6, un clasificador multi-cabeza int8 en TFLite para la capa de sensores de la malla.

Es relevante ahora porque propone un stack completo de inferencia privada en el borde (ThoxOnDeviceAI, ThoxMLXRuntime, ThoxRoute) con un registro de modelos que prioriza la ejecución on-device, después la malla y solo de forma explícita la nube. La colección se distribuye en safetensors, GGUF y MLX, con licencia mixta definida modelo a modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de colección; los tags indican variantes transformer, BitNet ternario y clasificadores TFLite int8 |
| Parametros totales | No disponible de forma agregada; el repositorio incluye modelos de 9M, 16M, 125M, 135M, 350M, 0.5B, 0.8B, 3B, 7B y 12B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explícita; se mencionan variantes ternarias (BitNet) e int8 (TFLite) |
| Idiomas soportados | Ingles (en); ThoxGlobal-7B se describe como asistente multilingue de host |
| Licencia | Mixta, definida en la model card de cada modelo (mixed-see-per-model-cards) |
| Formato de pesos | Safetensors, GGUF, MLX y TFLite (int8) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de cada modelo individual, sino que describe la composición de la colección. Los tags indican la presencia de modelos transformer conversacionales, modelos ternarios BitNet, clasificadores multi-cabeza en TFLite int8 (ThoxMesh-Head-C6) y modelos de tool calling (ThoxNeedle-Micro). El repositorio se etiqueta como librería MLX, lo que apunta a ejecución acelerada por Metal en plataformas Apple.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta un enfoque de evaluación propio: cada modelo reporta su resultado en una prueba interna denominada GATE49 (sobre 49 casos), con requisito de grounding en el lado del servidor para varios de ellos. ThoxNeedle-Micro incluye una evaluación held-out publicada sobre 255 ejemplos distintos para exact match y precisión de rechazo. La colección se desarrolla junto a componentes de runtime propios (ThoxOnDeviceAI, ThoxMLXRuntime, ThoxRoute), lo que sugiere un stack de despliegue integrado más que modelos aislados.

## Capacidades

- Generación de texto conversacional en inglés para asistentes on-device y de borde.
- Tool calling y function calling contra esquemas de herramientas de dispositivos THOX, con emisión de lista vacía cuando ninguna herramienta disponible satisface la petición (ThoxNeedle-Micro).
- Clasificación multi-cabeza para la capa de sensores de la malla: wake/sleep, enrutamiento de sensores y detección de presencia (ThoxMesh-Head-C6).
- Enrutamiento y triaje en malla (MeshStack).
- Modelos de rol específicos por dispositivo (ThoxKey, ThoxAir, ThoxClip, ThoxMini) que responden con la voz del dispositivo desde un host emparejado.
- Modelos de host de mayor tamaño para asistencia general (ThoxGlobal-7B multilingüe) y código (ThoxForge-7B).
- Modo de razonamiento con etiquetas think en al menos un modelo (ThoxEdge-0.8B se reporta como mejor con thinking desactivado).
- Capacidad de rechazo ante preguntas sobre detalles no públicos de THOX, por diseño.

## Casos de uso

- Asistencia on-device en dispositivos THOX: los modelos de rol (ThoxKey-9M-role, ThoxAir-16M-role, ThoxClip-9M-role, ThoxMini-125M-role) responden en la voz del dispositivo desde un host emparejado, manteniendo los datos del usuario fuera de la nube.
- Function calling en hardware THOX: ThoxNeedle-Micro recibe esquemas de herramientas y una petición de usuario y emite la llamada satisfactoria o una lista vacía; el 85,1% de exact match en 255 ejemplos held-out lo hace adecuado para integraciones con paso de confirmación previo a acciones físicas.
- Enrutamiento y triaje en malla: ThoxMesh-Head-C6 clasifica eventos de sensores y alertas en la capa de sensado con pesos int8 TFLite; la model card advierte de no desplegar la ruta de acciones (command parsing) con estos pesos.
- Asistente de borde con grounding: ThoxEdge-0.5B (47/49 en GATE49) y ThoxEdge-0.8B (46/49) sirven como asistentes de borde con grounding obligatorio en el lado del servidor, cumpliendo la política THOX de cero fallos duros.
- Asistencia de código en host local: ThoxForge-7B, de orientación a código y liberación restringida (gated), encaja en flujos de desarrollo que requieren ejecución local sin salida a la nube.
- Asistencia multilingüe en host: ThoxGlobal-7B, también gated, cubre escenarios de asistente de host con requisitos de varios idiomas.
- Enrutamiento local-first de peticiones: ThoxRoute prioriza ejecución on-device, después malla y solo con autorización explícita la nube, útil en arquitecturas que necesitan degradación controlada de rutas.
- Clasificación embebida en hardware muy restringido: los modelos de 9M a 135M permiten inferencia en dispositivos con presupuesto de cómputo mínimo, siempre que el host o la malla aporten el cómputo cuando el dispositivo no lo soporte.

## Benchmarks y rendimiento

| Modelo | Evaluación | Resultado | Referencia base |
|---|---|---|---|
| ThoxNeedle-Micro | Exact match (255 ejemplos held-out) | 85,1% | 54,12% (base passthrough) |
| ThoxNeedle-Micro | Precisión de rechazo | 89,86% | 60,14% (base) |
| ThoxNano-135M | GATE49 | 23/49 (con grounding requerido) | No disponible |
| ThoxFlux-350M | GATE49 | 20/49 (con grounding requerido) | No disponible |
| ThoxEdge-0.5B | GATE49 | 47/49 (con grounding en servidor) | No disponible |
| ThoxEdge-0.8B | GATE49 | 46/49 (mejor con thinking desactivado) | No disponible |
| ThoxMesh-Head-C6 | Barras internas THOX | Event classification y sensor alerting pasan; command parsing no | No disponible |
| ThoxUSB-Edge | Benchmark | Experimental, sin benchmark publicado | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son evaluaciones internas de THOX con sus propios conjuntos (GATE49 y el held-out de 255 ejemplos de ThoxNeedle-Micro).

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el tamaño del repositorio es de 4,9 GB, pero la model card advierte de que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponibles de forma explícita; los tags indican Apple Silicon (MLX, Metal) como plataforma objetivo principal, además de hardware embebido y nodos de escritorio THOX.
- Cabe en GPU de consumo: no confirmado en la información disponible; la familia incluye modelos de 135M a 0.8B que, por tamaño, son candidatos a ejecución local, pero la model card no publica requisitos por modelo.
- Opciones de despliegue: ThoxOnDeviceAI (interfaz Swift unificada), ThoxMLXRuntime (runtime MLX acelerado por Metal para Apple), ThoxRoute (enrutamiento local-first), además de formatos GGUF y TFLite para los modelos correspondientes.
- Latencia y throughput: no disponibles.
- Nota de calificación: la model card indica que ningún modelo se considera calificado para dispositivo salvo que su propia card registre una prueba on-device superada; varios modelos de rol se sirven desde un host emparejado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones por modelo que permitan una comparativa cuantitativa fiable con alternativas de la misma categoría. La información disponible solo permite comparar dentro de la propia colección:

| Modelo | Tamaño | Uso previsto | Evaluación publicada | Licencia |
|---|---|---|---|---|
| ThoxNeedle-Micro | No disponible | Function calling on-device | Exact match 85,1%; rechazo 89,86% | Mixta (ver card) |
| ThoxEdge-0.5B | 0.5B | Modelo de borde ajustado a factualidad | GATE49 47/49 con grounding | Mixta (ver card) |
| ThoxEdge-0.8B | 0.8B | Modelo onboard promovido de ThoxMini | GATE49 46/49 | Mixta (ver card) |
| ThoxNano-135M | 135M | Servido por malla para el nivel ThoxKey | GATE49 23/49 con grounding | Mixta (ver card) |
| ThoxFlux-350M | 350M | Modelo de instrucciones pequeño | GATE49 20/49 con grounding | Mixta (ver card) |
| ThoxGlobal-7B | 7B | Asistente de host multilingüe | No disponible (gated) | Mixta (ver card) |
| ThoxForge-7B | 7B | Modelo de host orientado a código | No disponible (gated) | Mixta (ver card) |
| ThoxNova-12B Core/Agent | 12B | Modelos de host | No disponible (gated) | Mixta (ver card) |

Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- Los modelos pequeños cometen errores factuales y pueden producir salida segura pero incorrecta; la model card remarca que los resultados medidos por cada modelo son la única afirmación válida.
- La cuantización intercambia precisión por tamaño.
- La calificación de dispositivo es por modelo y por card; aparecer en esta colección no constituye un certificado de envío.
- Licencia mixta: cada modelo lleva su licencia en su propio repositorio y una obra derivada no puede ser más libre que su base; las adiciones de THOX se cubren según lo indicado en cada card.
- Idiomas: la colección está etiquetada en inglés; solo ThoxGlobal-7B se describe como multilingüe.
- ThoxMesh-Head-C6: la model card advierte explícitamente de no desplegar la ruta de acciones (command parsing) con estos pesos, ya que no supera las barras internas.
- Varios modelos (ThoxGlobal-7B, ThoxForge-7B, ThoxMini-3B, ThoxNova-12B) son de liberación restringida (gated).
- ThoxUSB-Edge es experimental y no tiene benchmark publicado.
- Usos fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana; control no supervisado de dispositivos físicos o actuadores sin paso de confirmación; cualquier uso prohibido por la licencia del modelo.
- La model card indica que el repositorio era privado cuando se redactó; la nota de visibilidad de 2026-12-23 confirma que ahora es público, pero los términos de uso y licencia siguen aplicando.
- El recuento de parámetros no está verificado: no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/thox-device-models
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
