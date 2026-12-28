# nishiyanto/ComfyUI-ElizaNano

## Resumen

ComfyUI-ElizaNano es un paquete de nodos personalizados (*custom nodes*) para ComfyUI, no un modelo de lenguaje ni un conjunto de pesos entrenado por el autor. Lo publica el usuario nishiyanto en Hugging Face y está orientado a la generación de imágenes con los modelos Krea 2 Raw y Krea 2 Turbo, una familia de modelos de difusión (DiT) de 12,9 mil millones de parámetros con 28 bloques y 224 matrices lineales por bloque.

Su propuesta se articula en tres principios declarados por el autor: precisión orientada a la calidad (no omitir bloques tempranos o tardíos ni atención por defecto), un esquema de muestreo híbrido denominado *Root-and-River* (una etapa de alta frecuencia de ruido con CFG y prompt negativo usando el modelo Raw, seguida de un acabado de baja frecuencia de ruido con el modelo Turbo) y un refuerzo de identidad y detalle sin LoRA basado en recondicionamiento RMS-normalizado de 12 tomas y un refinado facial con denoise bajo.

El repositorio es relevante para desarrolladores que trabajan con ComfyUI y quieren controlar con precisión el pipeline de muestreo de Krea 2, especialmente en escenarios de semejanza de personas o personajes sin entrenar adaptadores. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia en los metadatos de Hugging Face, aunque el README indica MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paquete de nodos personalizados para ComfyUI; los modelos objetivo (Krea 2 Raw/Turbo) son DiT de 28 bloques |
| Parámetros totales | No disponible para el paquete de nodos; el modelo objetivo Krea 2 Turbo declara 12,9 B |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Menciona checkpoints `int8` y `w4a8` (p. ej. `eliza_nano_turbo_i8_edges_w4a8_attn.safetensors`); no detalla catálogo completo |
| Idiomas soportados | No disponible |
| Licencia | No disponible en metadatos de Hugging Face; el README indica MIT |
| Formato de pesos | No aplica al paquete (es código); los checkpoints referidos usan `.safetensors` |

## Arquitectura y entrenamiento

El paquete implementa ocho nodos: `ElizaNanoRootRiverSampler` (muestreo híbrido en dos etapas con traspaso exacto de sigma, de Raw con CFG a Turbo con CFG=1), `ElizaNanoCustomSampler` (ejecuta cualquier horario `SIGMAS` mediante `comfy.sample.sample`), `ElizaNanoSigmaSchedule` (genera sigmas por defecto del modelo o personalizados, con recorte opcional en el traspaso), `ElizaNanoConditioningRebalance` (rebalanceo Qwen3-VL de 12 tomas normalizado por RMS, con presets `balanced`, `detail`, `identity`, `subtle`, `uniform` y `custom`), `ElizaNanoIdentityPrompt` (prompt estructurado para personajes/celebrities con negativo fundamentado), `ElizaNanoLowDenoiseRefine` (refinado de regiones faciales, manos o texto con denoise 0,18–0,22 y máscara opcional), `ElizaNanoApexSM75` (parche de modelo con `int8_attn` desactivado por defecto, sin omisión de bloques, AdaLN fusionado opcional y protección frente a NaN) y `ElizaNanoModelAudit` (informa del número de bloques, recuento de dtypes y bytes totales, y verifica que no se omite nada).

No hay entrenamiento propio documentado. El autor indica que la idea de rebalanceo de condicionamiento está inspirada en `huwhitememes/comfyui-krea2-conditioning` y `nova452/ComfyUI-ConditioningKrea2Rebalance` (Apache-2.0), y que la estructura del parche de modelo se adapta de trabajo comunitario para SM75 (Turing). El pipeline recomendado encadena dos `UNETLoader` (Raw en `stage1_model`, Turbo en `stage2_model`), un `CLIPLoader` de tipo `krea2`, el VAE `qwen_image_vae`, `handoff_sigma` por defecto de 0,65 (rango sugerido 0,55–0,70), `stage1_steps=8`, `stage2_steps=6` y `stage2_cfg=1,0`. Para salida a 2K recomienda generar a 1024² y luego usar `AnimaPixelDecoderDecode` (`qwen2d_fullpid_real2x`) o un upscale latente, argumentando que ejecutar el DiT de 12,9 B directamente a 2K multiplica por unas 16 veces el coste de atención.

## Capacidades

- Muestreo híbrido en dos etapas con traspaso exacto de sigma entre modelos Raw y Turbo.
- Preservación de identidad y semejanza sin LoRA mediante recondicionamiento RMS-normalizado de 12 tomas y prompt estructurado.
- Refinado de regiones concretas (rostro, manos, texto) con denoise controlado (0,18–0,22) y máscara opcional.
- Control explícito de bloques y pasos omitidos (por defecto, ninguno), con auditoría de arquitectura e inspección de dtypes.
- Soporte de prompt negativo únicamente en la etapa Raw (CFG ≈ 3,5–4,5).
- Integración con el codificador Qwen3-VL de Krea 2, que incluye torre de visión para condicionamiento por imagen de referencia.
- Compatibilidad con horarios `SIGMAS` personalizados y trazado de la salida a 2K mediante decodificador/upscaler externo.
- No implementa tool calling, agentes, modo de razonamiento ni procesamiento de lenguaje natural general: es un paquete de nodos de imagen.

## Casos de uso

- Generación fotorrealista con diversidad controlada: el modo Root-and-River introduce el prompt negativo en la etapa Raw (CFG 3,5–4,5) y acaba con Turbo a CFG=1, permitiendo variedad compositiva sin perder calidad de acabado.
- Semejanza de personas o personajes sin entrenar LoRA: combinando `ElizaNanoIdentityPrompt`, `ElizaNanoConditioningRebalance` con preset `identity` y refinado facial a denoise 0,18–0,22, se obtiene un flujo de trabajo completo de identidad para producción de retratos.
- Refinado selectivo de defectos en manos, texto o caras: `ElizaNanoLowDenoiseRefine` con máscara evita regenerar la imagen completa, útil para retoques tras iteraciones previas.
- Auditoría de checkpoints cuantizados: `ElizaNanoModelAudit` informa número de bloques y dtypes para verificar que un fichero de 7,5–9,8 GB puede deber su tamaño a cuantización y no a capas eliminadas.
- Despliegue rápido en entornos de dos GPU económicas (por ejemplo, 2×T4): el pipeline permite asignar Raw y Turbo a GPUs distintas o alternar secuencialmente sin swapping costoso.
- Flujos de generación a 2K optimizados: se genera a 1024² y se reescala con `AnimaPixelDecoderDecode` o upscale latente, evitando el coste 16× de atención del DiT a 2K.
- Integración en flujos de trabajo con imágenes de referencia: uso del codificador Qwen3-VL con torre de visión junto con `ComfyUI-Krea2Moodboard` o `krea2_reference.py` de diffusers para condicionamiento por referencia sin LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints cuantizados referidos ocupan entre 7,5 y 9,8 GB, por lo que se necesita al menos esa cantidad de VRAM por modelo cargado; con dos modelos (Raw y Turbo) se recomienda disponer de ambos en memoria o alternar secuencialmente.
- Configuración sugerida por el autor: en 2×T4, colocar Raw en GPU0 y Turbo en GPU1 si ComfyUI está configurado en multi-GPU; en caso contrario, el swap secuencial funciona.
- GPU recomendadas: no disponibles como lista explícita; el autor menciona específicamente Turing/SM75 como destino del parche `ElizaNanoApexSM75` (con advertencia de uso bajo responsabilidad) y 2×T4 como entorno de referencia.
- Opciones de despliegue: ComfyUI con dos nodos `UNETLoader`, `CLIPLoader` tipo `krea2`, VAE `qwen_image_vae` y el decodificador `AnimaPixelDecoderDecode` para salida 2K. No se documentan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Alternativa | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ComfyUI-ElizaNano | Paquete de nodos ComfyUI | No aplica | No disponible | No disponible en HF; README indica MIT | Root-and-River híbrido, rebalanceo de condicionamiento y refinado de regiones |
| comfyui-krea2-conditioning (huwhitememes) | Paquete de nodos ComfyUI | No aplica | No disponible | Apache-2.0 | Fuente citada por el autor para la idea de rebalanceo |
| ComfyUI-ConditioningKrea2Rebalance (nova452) | Paquete de nodos ComfyUI | No aplica | No disponible | Apache-2.0 | Fuente citada por el autor para la idea de rebalanceo |
| Krea 2 Turbo (modelo objetivo) | Modelo de difusión DiT | 12,9 B | No disponible | No disponible | 28 bloques, 224 matrices lineales por bloque; el paquete lo orquesta |

## Limitaciones y advertencias

- Es un paquete de nodos, no un modelo autónomo: su comportamiento depende completamente de los checkpoints Krea 2 Raw y Turbo, el codificador Qwen3-VL y el VAE `qwen_image_vae`.
- El repositorio tiene 0 descargas y 0 likes en el momento del análisis; no hay validación comunitaria ni incidencias documentadas.
- La licencia MIT figura en el README pero no en los metadatos de Hugging Face: conviene verificarla antes de uso comercial.
- El propio autor advierte que el parche `ElizaNanoApexSM75` para SM75 (Turing) se basa en trabajo comunitario y es "a usar bajo responsabilidad".
- El autor prohíbe explícitamente usar `multiplier` legado ×4 sin renormalización, lo que viene a reconocer que el código puede degradar la imagen si se configura de forma incorrecta.
- La generación directa a 2K multiplica el coste de atención aproximadamente por 16; se recomienda generar a 1024² y escalar después.
- Los flujos de identidad o semejanza facial sin LoRA dependen de prompts estructurados y de la preservación de tokens de identidad en el modelo Raw; no se documentan métricas objetivas de calidad ni de equidad.
- No hay datos de sesgos, idiomas, límites de longitud o alucinación porque el componente no procesa texto generativo.
- El uso de imágenes de personas reales o celebrities implica obligaciones legales y éticas de derechos de imagen que el repositorio no aborda.

## Enlaces

- Página del repositorio en Hugging Face: https://huggingface.co/nishiyanto/ComfyUI-ElizaNano
- Repositorio citado como inspiración del rebalanceo de condicionamiento: `huwhitememes/comfyui-krea2-conditioning`
- Repositorio citado como inspiración del rebalanceo de condicionamiento: `nova452/ComfyUI-ConditioningKrea2Rebalance`
- Extensión referida para condicionamiento por imagen de referencia: `ComfyUI-Krea2Moodboard` (RedNodeAI)
- Script referido de diffusers: `krea2_reference.py`
