# zjgkkn/qwen3.5-2b-steam-reviews-lora

## Resumen

`zjgkkn/qwen3.5-2b-steam-reviews-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario zjgkkn y publicado en Hugging Face. Su tarea es especializada y acotada: a partir de una captura de pantalla de un videojuego, junto con su año de lanzamiento, generos de Steam y etiquetas de usuario, predice cuantas resenas de usuarios recibira el juego en Steam y que porcentaje de ellas sera positivo.

El adaptador no genera texto libre, sino que lee las probabilidades de los diez tokens de digito (0-9) inmediatamente despues del prompt para producir dos clases: una para el volumen de resenas y otra para la proporcion de resenas positivas. Esto lo convierte en un modelo de clasificacion multimodal encubierto, con una salida estructurada de dos digitos como `7 6`.

Es relevante como ejemplo de adaptacion LoRA eficiente sobre un modelo multimodal pequeno (2B parametros) para una tarea de prediccion con datos tabulares y visuales, con evaluacion publicada sobre juegos no vistos en entrenamiento. El repositorio ocupa 0,2 GB, lo que refleja que solo se distribuyen los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B (modelo multimodal image-text-to-text) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y probado en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion y MLP de cada capa del modelo de lenguaje, ademas de los bloques del codificador visual (`visual.blocks`) y el merger (`visual.merger`). El modelo base Qwen3.5-2B es un modelo multimodal de 2B parametros que procesa imagen y texto.

El entrenamiento utilizo el FronkonGames Steam Games Dataset (MIT) con juegos lanzados en Steam entre 2013 y 2026: hasta cuatro capturas por juego (miniaturas 600x338 de Steam), ano de lanzamiento, generos, etiquetas de usuario y el recuento de resenas y porcentaje positivo que mostraba la pagina de la tienda en noviembre de 2026. Se entrenaron 105 059 juegos de 2013-2025 y 13 258 de 2026. La perdida usa objetivos HL-Gauss (sigma = 0,60) sobre las diez clases de resenas, con hasta diez etiquetas filtradas por juego y un 10% de dropout de etiquetas para que funcionen prompts sin etiquetas. Los datos no se distribuyen.

## Capacidades

- Prediccion del volumen de resenas de Steam (clases 0-9: de 0 a 10 000 o mas resenas) a partir de una captura, ano, generos y etiquetas.
- Prediccion de la proporcion de resenas positivas (clases 0-9: de menos del 50% a 98-100%).
- Uso de probabilidades de tokens de digito para obtener una prediccion mas fina (media esperada de la clase) en lugar de solo la clase modal.
- Entrada multimodal: imagen (captura de pantalla) mas texto estructurado.
- Funcionamiento sin etiquetas (solo captura, ano y generos), con rendimiento algo inferior.
- Procesamiento de multiples capturas por juego con promediado de predicciones.
- Salida estructurada de dos digitos o `-` cuando hay menos de 10 resenas.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Prediccion de rendimiento comercial de juegos indie: un estudio puede introducir capturas, ano, generos y etiquetas de su juego antes del lanzamiento para estimar el orden de magnitud de resenas esperadas y la proporcion positiva, y decidir ajustes de marketing o posicionamiento.
- Analisis de mercado por genero y ano: comparar predicciones entre juegos del mismo ano y genero principal para identificar que combinaciones visuales y de etiquetas se asocian con mayor volumen de resenas.
- Filtrado previo en catalogos de Steam: integrar el adaptador en un pipeline que priorice juegos con alta probabilidad de traccion a partir de sus capturas y metadatos, para estudios de cartera o scouting de titulos.
- Juegos de prediccion y demos interactivas: el autor lo usa en el juego de navegador Shot Call, donde dos jugadores comparan dos juegos de 2026 del mismo genero y eligen el que tendra mas resenas; el adaptador sirve como oraculo de referencia.
- Evaluacion de diseno de portadas y capturas: generar variantes de capturas de un mismo juego y medir como cambia la prediccion de resenas positivas, como senal cualitativa de atractivo visual.
- Investigacion sobre sesgos visuales en marketing de videojuegos: usar el adaptador como sonda para estudiar que elementos visuales correlacionan con volumen de resenas y valoraciones positivas en el conjunto de datos de Steam 2013-2026.
- Demo educativa de LoRA multimodal: servir como ejemplo reproducible de adaptacion PEFT sobre un modelo de 2B para una tarea de regresion discretizada con evaluacion publicada.

## Benchmarks y rendimiento

Evaluacion sobre juegos no vistos en entrenamiento. La prediccion de un juego es la media sobre sus capturas. Un par de juegos del mismo ano y genero principal con recuentos de resenas que difieren al menos el doble se ordena correctamente cuando el juego con mas resenas tiene la prediccion mas alta; el azar es del 50%.

| Metrica | 2026: 3 315 juegos, todas las capturas | 2013-2025: 2 000 juegos, una captura cada uno |
|---|---|---|
| Pares en orden correcto | 79,8% | 78,5% |
| Pares con diferencia cuatruple, juego mayor con 10+ resenas | 85,9% | 83,7% |
| Clase exacta de resenas | 33,6% | 28,3% |
| Clase de resenas a lo sumo una clase de diferencia | 73,5% | 70,1% |
| Error de la proporcion de resenas positivas, juegos con 10+ resenas | 11,2 puntos | 11,3 puntos |

Con cero etiquetas (solo captura, ano y generos), el adaptador ordena correctamente el 74,9% de los pares de 2026 (81,1% en pares con diferencia cuatruple).

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 8 GB en bfloat16, segun indica el autor.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090); tambien A100, H100 y similares para despliegue en servidor.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en bfloat16.
- Opciones de despliegue: el autor proporciona `predict.py` con PyTorch, Transformers y PEFT (probado con Python 3.12, PyTorch 2.11, Transformers 5.23 y PEFT 0.22). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El adaptador es una tarea muy especializada (prediccion de resenas de Steam) y no se identifican alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los recuentos de resenas son una instantanea: los juegos de 2026 llevaban semanas o meses a la venta cuando se recogieron los datos, por lo que las predicciones para juegos recientes estan sesgadas hacia recuentos bajos.
- El modelo solo ve una captura de pantalla, el ano, los generos y hasta diez etiquetas filtradas; el precio, los trailers, el marketing y el propio juego son invisibles para el.
- Conoce unicamente Steam: su audiencia, etiquetas y generos de 2013-2026; no generaliza a otras plataformas ni a periodos fuera de ese rango.
- La salida es una clasificacion en diez clases, no una regresion continua; la clase exacta acierta en torno al 28-34% de los casos, aunque el orden relativo entre juegos es mas fiable (78-80%).
- Riesgo de alucinacion: el adaptador no genera texto libre, pero la lectura de probabilidades de tokens de digito puede producir clases poco calibradas si el prompt se desvia del formato de entrenamiento.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; permite uso comercial con las obligaciones de la licencia.
- El modelo no esta afiliado ni respaldado por Valve; Steam es una marca de Valve Corporation.
- Los datos de entrenamiento no se distribuyen, lo que dificulta la reproduccion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjgkkn/qwen3.5-2b-steam-reviews-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo de recogida de datos, entrenamiento y evaluacion: https://github.com/kvladsrc/gym/tree/main/qwen_review
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/zjgkkn/steam-review-forecaster
- Juego de navegador Shot Call: https://shotcall.bonfirelit.dev/
