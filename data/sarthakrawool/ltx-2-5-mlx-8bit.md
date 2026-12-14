# SarthakRawool/LTX-2.5-MLX-8bit

## Resumen

LTX-2.5-MLX-8bit es una conversión cuantizada a 8 bits del modelo de generación de vídeo LTX-2.5 de Lightricks, empaquetada en formato MLX para su ejecución en Apple Silicon. El bundle, publicado por SarthakRawool, incluye la pila completa de generación: el transformer DiT destilado, el codificador de texto Gemma-4 de 12B, el conector, los VAE (vídeo y audio), el vocoder, la cabeza de duración y los upscalers espacial y temporal. No se trata de un recorte del transformer únicamente, sino de una instalación local autocontenida pensada para integrarse en la familia `ltx-2.5-8bit` de la aplicación Shuttrr.

El modelo resuelve la generación de vídeo corto a partir de texto o de un primer fotograma, con audio sincronizado incluido en la salida. La cuantización int8 con grupo 64 se aplica exclusivamente a los `transformer_blocks`, siguiendo la receta ya validada en LTX-2.3. El autor reporta una similitud coseno de 0.99824 frente al DiT en bf16 sobre las mismas entradas, un valor que sitúa esta conversión notablemente más cerca del original que la de la generación anterior.

La relevancia de esta ficha radica en que documenta una ruta de despliegue local de vídeo generativo con audio en hardware de consumo de Apple, con métricas medidas en un Mac Studio M5 Max de 64 GB de memoria unificada: 40 segundos y 22,3 GiB de pico en la configuración `stream_tight` a 704 × 448 y 97 fotogramas, y 33,5 segundos con 41,5 GiB de pico en una ejecución completa de 4 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (diffusion transformer) destilado, con codificador de texto Gemma-4, conector, VAE de vídeo y audio, vocoder, duration head y upscalers |
| Parametros totales | no disponible (el bundle completo ocupa 45,2 GB en repositorio; el transformer int8 pesa 19 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con grupo 64 aplicado solo a `transformer_blocks`; no existe variante int4 (rechazada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (con revenue gate y cláusula de no competencia en el Anexo A) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base LTX-2.5 de Lightricks emplea una arquitectura de diffusion transformer (DiT) destilada para generación de vídeo, acompañada de un codificador de texto Gemma-4 de 12B parámetros (13 GB en el bundle). La pila completa incluye un conector de 5,9 GB que proyecta las representaciones del codificador de texto al espacio del DiT, dos VAE separados para vídeo y audio, un vocoder para la síntesis de la pista sonora, una cabeza de duración que determina la longitud de la secuencia generada y dos upscalers (espacial x2 y temporal x2) para aumentar la resolución de la salida.

La conversión a MLX aplica cuantización int8 con tamaño de grupo 64 exclusivamente a los bloques del transformer, manteniendo el resto de componentes sin modificar respecto a la conversión base. El autor documenta que la receta se leyó del checkpoint q8 ya publicado de LTX-2.3 en lugar de inventarse, y registra los parámetros en `QUANT-RECIPE.json`. La validación frente al DiT en bf16 sobre las mismas entradas arroja una similitud coseno de 0.99824, frente a 0.99238 de LTX-2.3 en la misma prueba. Se descartó deliberadamente una variante int4: la salida del conector en posiciones de token válidas daba 0.996728 frente a un suelo bf16 de 0.999879, es decir, 27 veces el error angular de referencia. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado incluido en la salida.
- Generación de vídeo a partir de un primer fotograma (image-to-video), también con pista de audio.
- Generación audio-vídeo conjunta mediante VAE de audio y vocoder dedicados.
- Muestreo con 11 pasos destilados, lo que reduce el coste de inferencia frente a modelos de difusión no destilados.
- Upscaling espacial x2 y temporal x2 de la secuencia generada.
- Control de duración mediante la cabeza de duración del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo generativo de vídeo, no de texto conversacional).
- Capacidades multilingües: no disponible (los idiomas del pipeline no están documentados).

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeos de pocos segundos con audio a partir de un prompt de texto, adecuado para prototipado rápido de creatividades en agencias que trabajen en Mac.
- Storyboarding y previsualización audiovisual: a partir de un primer fotograma se genera una secuencia animada con sonido, útil para validar ritmo y composición antes de producción final.
- Creación de contenido para redes sociales: clips de 4 segundos con pista de audio integrada, generados localmente sin depender de servicios en la nube.
- Iteración de conceptos en estudios de animación: el muestreo en 11 pasos destilados y los tiempos medidos (33,5 s para una ejecución completa) permiten ciclos de prueba y error rápidos sobre hardware de escritorio.
- Generación de material de audio-vídeo para doblaje o sonorización preliminar: el vocoder y el VAE de audio permiten obtener una banda sonora coherente con la escena generada.
- Automatización de pipelines de vídeo en local: al ser un bundle autocontenido en MLX, puede integrarse en flujos de trabajo por lotes en estaciones Apple silicon sin conexión a internet, útil en entornos con requisitos de privacidad.
- Escalado de resolución de material generado: los upscalers espacial y temporal permiten partir de una generación a 704 × 448 y aumentarla antes de la entrega final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de rendimiento medidas en un Mac Studio M5 Max de 64 GB:

| Configuracion | Valor medido |
|---|---|
| `stream_tight`, 704 × 448, 97 fotogramas | 40,0 s, 22,3 GiB de pico |
| Ejecución completa de 4 s (job `8758e5095ea0`, seed 7) | 33,5 s, 41,5 GiB de pico |
| Carga en frío / carga en caliente (rung residente) | 37,3 s / 35,2 s |
| Suelo del codificador de texto | 20,3 GB |
| Pasos de muestreo | 11 destilados |
| Similitud coseno int8 vs bf16 (N=5632) | 0.99824 |
| Similitud coseno int8 de LTX-2.3 vs bf16 (misma prueba) | 0.99238 |

## Requisitos de hardware

- VRAM estimada: 22,3 GiB en la configuración `stream_tight` de menor coste; 41,5 GiB en ejecución completa a máxima velocidad; suelo de 20,3 GB para el codificador de texto.
- Memoria unificada recomendada: 64 GB en Apple silicon, configuración medida y recomendada por el autor.
- GPU recomendadas: Apple silicon con MLX (Mac Studio M5 Max de 64 GB es la referencia medida). No hay datos para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: el modelo está empaquetado para Apple silicon; no se documenta compatibilidad con GPU de consumo tipo RTX 4090.
- Opciones de despliegue: Shuttrr con la familia `ltx25`; opción de streaming desde SSD con `xocialize/ltx-2.5-granules` para evitar cargar el DiT en memoria residente.
- Latencia y throughput: 40,0 s para 97 fotogramas a 704 × 448; 33,5 s para una ejecución completa de 4 segundos; carga en caliente de 35,2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-MLX-8bit (esta ficha) | no disponible (bundle 45,2 GB) | no disponible | coseno 0.99824 vs bf16; 40 s / 22,3 GiB en M5 Max | LTX-2 Community License | MLX, Apple silicon, vía Shuttrr |
| LTX-2.3 q8 (referencia del autor) | no disponible | no disponible | coseno 0.99238 vs bf16 en la misma prueba | LTX-2 Community License | checkpoint q8 publicado |
| Variante transformer-only int8 de `mlx-community` | no disponible | no disponible | no disponible | no disponible | MLX, solo transformer |
| LTX-2.5 base (Lightricks) | no disponible | no disponible | no disponible | LTX-2 Community License | pesos originales en bf16 |

## Limitaciones y advertencias

- La licencia LTX-2 Community License incluye un umbral de ingresos (revenue gate) y una cláusula de no competencia en el Anexo A, lo que restringe el uso comercial en determinados supuestos; es imprescindible revisar `LICENSE.md` antes de desplegar en producción.
- El modelo está empaquetado exclusivamente para Apple silicon con MLX; no hay soporte documentado para CUDA, ROCm ni otros backends.
- No existe variante int4 y el autor la rechaza explícitamente por degradación de la salida del conector (27 veces el error angular de referencia), por lo que no debe intentarse una cuantización más agresiva sin validación propia.
- La similitud coseno reportada solo es comparable dentro del mismo arnés de evaluación; no debe contrastarse con cifras de otras herramientas.
- El bundle no dispone de descarga con un clic en Shuttrr: es una entrada de catálogo local que requiere instalación manual.
- Riesgo de alucinación visual y de incoherencias temporales inherente a los modelos de difusión de vídeo; no se documentan sesgos específicos.
- Idiomas soportados no documentados, lo que impide garantizar calidad multilingüe en los prompts.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las métricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/SarthakRawool/LTX-2.5-MLX-8bit
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Repositorio Shuttrr: https://github.com/sarthakrawool/shuttrr
- Granules para streaming desde SSD: https://huggingface.co/xocialize/ltx-2.5-granules
