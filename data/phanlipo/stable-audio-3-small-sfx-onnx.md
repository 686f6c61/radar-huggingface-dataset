# phanlipo/stable-audio-3-small-sfx-onnx

## Resumen

`phanlipo/stable-audio-3-small-sfx-onnx` es una conversión a ONNX en cuantización de 4 bits del modelo de generación de efectos de sonido `stabilityai/stable-audio-3-small-sfx` de Stability AI, preparada para ejecutarse con `onnxruntime-web` en el navegador. No es un modelo completo por sí mismo: contiene únicamente las partes que difieren del bundle de música `lsb/stable-audio-3-small-music-onnx`, con el que comparte bit a bit el codificador de texto T5Gemma y el decodificador SAME-S.

El repositorio aporta el diffusion transformer con los pesos de SFX (unos 380 MB en `onnx/dit_q4.onnx` más cuatro ficheros de datos), el grafo del codificador de texto con el embedding de padding específico de SFX y el `number_conditioner` que incrusta la duración. Las capas lineales se cuantizan con `MatMulNBits` en int4 simétrico, con tamaño de bloque 16.

Su relevancia práctica es acotada pero concreta: permite inferencia de texto a audio de efectos de sonido en el cliente, sin servidor, dentro de un navegador, algo poco habitual en modelos de audio de esta familia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y ocupa 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con codificador de texto T5Gemma y decodificador SAME-S |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por texto y duración) |
| Tipos de cuantización | int4 `MatMulNBits`, simétrico, block size 16; escala = máximo absoluto con signo / −8, redondeo half to even |
| Idiomas soportados | no disponible |
| Licencia | Stability AI Community License (con Gemma Terms of Use para el codificador de texto) |
| Formato de pesos | ONNX (grafo `.onnx` + ficheros `.data` por chunks) |

## Arquitectura y entrenamiento

El modelo base es un sistema de texto a audio de Stability AI con un diffusion transformer como generador, un codificador de texto T5Gemma para las condiciones textuales y un decodificador SAME-S para pasar de latentes a forma de onda. El repositorio no reentrena nada: los grafos son los del bundle de música y solo se sustituyen los pesos por los de SFX, verificados tensor a tensor. El codificador de texto y el decodificador son idénticos bit a bit a los del bundle de música; las diferencias están en el DiT, el embedding de padding del codificador de texto y el `number_conditioner` de duración.

La cuantización se aplica solo a capas lineales, en int4 simétrico con bloque de 16. Al reconstruir el DiT de música desde los pesos oficiales con este mismo procedimiento se reproduce el bundle de música salvo 127 bytes de empates de redondeo en unos 380 MB. Una llamada al DiT comparada con la exportación float32 de Stability (`stabilityai/stable-audio-3-optimized`, `onnx/sa3-sm-sfx/dit.onnx`) da una similitud coseno de 0,87–0,94, que es el coste esperado de 4 bits. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por preferencias.

## Capacidades

- Generación de efectos de sonido a partir de texto (text-to-audio), con prompts que empiezan por `TrackType: SFX.` según la guía de prompting de Stability.
- Condicionamiento por duración mediante el `number_conditioner` del modelo.
- Ejecución en navegador con `onnxruntime-web`, sin backend de servidor.
- Compartición de pesos con el bundle de música: reutiliza `tokenizer/`, `text_encoder_q4_chunk_*.data` y `decoder_q4*` de `lsb/stable-audio-3-small-music-onnx`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; el modelo es exclusivamente de generación de audio.

## Casos de uso

- Efectos de sonido para prototipos web: integrar el modelo en una demo de navegador con `onnxruntime-web` para generar SFX bajo demanda sin enviar prompts a un servidor, aprovechando que el DiT cuantizado ocupa unos 380 MB.
- Diseño de sonido para videojuegos indie: generar variantes de impactos, pasos o ambientes a partir de prompts cortos con `TrackType: SFX.`, ajustando la duración con el `number_conditioner`.
- Herramientas de edición de audio en el cliente: añadir una función de "generar efecto" en una aplicación web de edición que ya cargue el bundle de música, reutilizando tokenizer, codificador y decodificador.
- Maquetas de interfaces y UX sonora: producir rápidamente sonidos de notificación, clics o transiciones para validar una interfaz antes de encargar audio definitivo.
- Investigación sobre cuantización de modelos de audio: usar el repositorio como referencia reproducible de cuantización int4 `MatMulNBits` con métricas de fidelidad publicadas (coseno 0,87–0,94 frente a float32).
- Educación y demos de IA generativa de audio: mostrar en un taller cómo un modelo de difusión de audio puede ejecutarse íntegramente en el navegador con pesos de 4 bits.
- Generación de SFX para contenido de baja latencia en el borde: desplegar en entornos donde no se quiere depender de una API externa y el coste de 4 bits es aceptable frente al float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la fidelidad de la cuantización: similitud coseno de 0,87–0,94 en una llamada al DiT frente a la exportación float32 de Stability, y una diferencia de 127 bytes de empates de redondeo en ~380 MB al reconstruir el bundle de música.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el DiT cuantizado pesa ~380 MB y el repositorio completo 0,4 GB, a lo que hay que sumar los pesos del bundle de música (tokenizer, codificador de texto y decodificador) que no están incluidos.
- GPU recomendadas: no disponible. El destino declarado es `onnxruntime-web`, es decir, ejecución en navegador, potencialmente con aceleración WebGPU o WASM.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay datos publicados de consumo de memoria en inferencia.
- Opciones de despliegue: `onnxruntime-web` (objetivo principal); `onnxruntime` en otros entornos; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phanlipo/stable-audio-3-small-sfx-onnx` | SFX, ONNX para navegador | int4 `MatMulNBits` | no disponible | Stability AI Community License | Hugging Face, 0 descargas |
| `stabilityai/stable-audio-3-small-sfx` | SFX, modelo base | float32 / original | no disponible | Stability AI Community License | Hugging Face |
| `lsb/stable-audio-3-small-music-onnx` | Música, ONNX para navegador | int4 `MatMulNBits` | no disponible | no disponible en la información | Hugging Face |
| `stabilityai/stable-audio-3-optimized` | Exportación ONNX float32 | float32 | no disponible | Stability AI Community License | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no hay datos de benchmarks que permitan comparar calidad de generación entre ellos.

## Limitaciones y advertencias

- El repositorio está incompleto por diseño: sin `tokenizer/`, `text_encoder_q4_chunk_*.data` y `decoder_q4*` de `lsb/stable-audio-3-small-music-onnx` no se puede ejecutar.
- La cuantización a 4 bits introduce pérdida de fidelidad medible (coseno 0,87–0,94 frente a float32); no es adecuado si se requiere máxima calidad de audio.
- Licencia restrictiva: gratuita para investigación, uso no comercial y organizaciones con menos de 1 millón de dólares de ingresos anuales; el uso comercial requiere registro con Stability AI. El codificador de texto se rige además por Gemma Terms of Use.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de prompts de efectos de sonido.
- El modelo está pensado para prompts con el prefijo `TrackType: SFX.` y duraciones cortas; no se documenta su comportamiento con prompts largos o de música.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni soporte conocido.
- Riesgo de alucinación no evaluado: no hay datos sobre la fidelidad semántica entre prompt y audio generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phanlipo/stable-audio-3-small-sfx-onnx
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx
- Bundle de música complementario: https://huggingface.co/lsb/stable-audio-3-small-music-onnx
- Exportación ONNX float32 de Stability: https://huggingface.co/stabilityai/stable-audio-3-optimized
- Licencia: `LICENSE.md` en el repositorio
- Términos de Gemma: `LICENSE_GEMMA.md` en el repositorio
- Avisos de cambios: `NOTICE` en el repositorio
