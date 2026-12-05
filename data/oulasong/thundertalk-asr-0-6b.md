# Oulasong/ThunderTalk-ASR-0.6B

## Resumen

ThunderTalk ASR 0.6B es un modelo de reconocimiento automático del habla (ASR) especializado en dictado en chino, inglés y code-switching chino-inglés. Lo desarrolla Oulasong como modelo por defecto de ThunderTalk, una aplicación gratuita de entrada por voz para macOS que se ejecuta en Macs con Apple Silicon y 16 GB de memoria o más.

El modelo parte de Qwen/Qwen3-ASR-0.6B (Alibaba Cloud, Apache 2.0) y se ha afinado y cuantizado para inferencia en la GPU del Mac mediante MLX: el decodificador de texto está en 8 bits y el codificador de audio se mantiene en float16, con un peso total de aproximadamente 1,2 GB. La cuantización a 8 bits reduce a la mitad la lectura de memoria por token decodificado, lo que se traduce en una velocidad de decodificación de unos 12 ms por token frente a los 36 ms del modelo base en float16.

Su relevancia actual radica en dos aspectos: por un lado, mejora la precisión del modelo base en dictado real (tasa de error de tokens del 7,7 % frente al 8,7 %) y, sobre todo, en el reconocimiento de nombres propios y términos técnicos (80,4 % de acierto frente a versiones previas); por otro, es un ejemplo de despliegue local eficiente de un modelo ASR en hardware de consumo Apple. La licencia es propia (thundertalk-model-license), con restricciones para uso comercial por parte de empresas grandes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (ASR basado en Qwen3-ASR, encoder de audio + decoder de texto) |
| Parámetros totales | 397.819.904 (dato real de safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits en el decoder de texto, float16 en el encoder de audio (1,2 GB) |
| Idiomas soportados | chino (zh), inglés (en) y code-switching chino-inglés |
| Licencia | thundertalk-model-license (licencia propia, ver sección de limitaciones) |
| Formato de pesos | safetensors, MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3-ASR-0.6B, un sistema ASR compuesto por un encoder de audio y un decoder de texto de tipo transformer. ThunderTalk ASR 0.6B conserva esa arquitectura y aplica cuantización selectiva: el decoder de texto se cuantiza a 8 bits mientras que el encoder de audio permanece en float16, lo que da un tamaño de aproximadamente 1,2 GB y permite ejecución en la GPU del Mac mediante MLX.

El entrenamiento parte de datos de habla sintética generada a partir de frases propias de ThunderTalk, junto con los conjuntos públicos ASCEND (CC BY-SA 4.0) y FLEURS (CC BY 4.0). La versión v2 se entrenó específicamente en nombres que la gente dicta hoy (modelos, herramientas de agentes, términos de desarrollo, finanzas y ámbito académico) y en puntuación. Según la model card, v2 es la media de dos rondas de entrenamiento fusionadas con fuerza 0,7; a fuerza completa las rondas escriben más nombres (90 % en los dos primeros grupos) pero empiezan a "oír" palabras inglesas en chino puro, por lo que se eligió 0,7 como compromiso. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción) en chino, inglés y habla mixta chino-inglés.
- Dictado de utterances cortas y de grabaciones largas (hasta varios minutos: se reportan pruebas con clips de 1,1 a 4,4 minutos).
- Reconocimiento mejorado de nombres propios y términos técnicos: modelos, herramientas de agentes, términos de desarrollo (Claude Code, Supabase, MLX, PyTorch), finanzas y ámbito académico.
- Puntuación: en 40 dictados reales, v2 escribe 306 puntos y signos de interrogación donde v1 escribía 202 y unía el resto con comas.
- Soporte de hotwords y de la función "Names on screen" de la app ThunderTalk para cubrir nombres no vistos durante el entrenamiento (65 nombres no entrenados pasan del 54,7 % al 69,3 % de acierto al añadirlos como hotwords).
- Inferencia local en Apple Silicon mediante MLX, con decodificación token a token a unos 12 ms por token de salida.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Dictado por voz en macOS: es el modelo por defecto de la app ThunderTalk en Macs Apple Silicon con 16 GB o más, pensado para transcribir dictado diario en chino, inglés o mezcla de ambos con baja latencia (12 ms por token).
- Transcripción de reuniones y notas de voz largas: el modelo se ha evaluado con clips de 1,1 a 4,4 minutos y mantiene tasas de error bajas en chino largo (4,3 %) y en inglés largo (5,9 %), lo que lo hace adecuado para notas de voz y grabaciones de reuniones breves.
- Documentación técnica dictada: su mejora en términos de desarrollo y de agentes (86,4 % de acierto en nombres del grupo "developer and AI terms") lo hace útil para dictar nombres de librerías, frameworks y comandos en entornos de programación.
- Entrada de texto en flujos bilingües: para usuarios que alternan chino e inglés en la misma frase, el modelo está entrenado explícitamente en code-switching (13,3 % de error en clips cortos mixtos).
- Aplicaciones de accesibilidad: sustitución de teclado por voz en escritorio, con inferencia local que evita enviar audio a la nube y funciona sin conexión.
- Investigación en ASR y en adaptación de dominio: al ser un fine-tuning documentado de Qwen3-ASR-0.6B con datos y métricas publicadas, sirve como referencia para estudiar el efecto de la cuantización a 8 bits y del ajuste en nombres propios sobre la precisión.
- Prototipado de dictado en apps de terceros (sujeto a licencia): integrable mediante MLX en aplicaciones macOS, siempre que se cumplan las condiciones de la licencia para uso no comercial o para empresas pequeñas.

## Benchmarks y rendimiento

Tasa de error de tokens (caracteres CJK y palabras latinas; mayúsculas, puntuación, numerales y muletillas normalizados) sobre el conjunto de prueba estándar de ThunderTalk: 44 grabaciones con transcripciones de referencia humanas, decodificadas por la ruta de dictado de la app en un M3 Max. Menor es mejor.

| Categoría | Qwen3-ASR-0.6B | v1 | v2 |
|---|---|---|---|
| Todas | 8,7 % | 8,0 % | 7,7 % |
| Chino corto | 6,9 % | 6,3 % | 6,3 % |
| Inglés corto | 20,2 % | 17,2 % | 16,2 % |
| Mixto chino-inglés corto | 16,1 % | 14,7 % | 13,3 % |
| Chino largo (1,7–4,4 min) | 5,6 % | 4,4 % | 4,3 % |
| Mixto largo (1,1–3,1 min) | 11,4 % | 10,8 % | 11,3 % |
| Inglés largo (1,6–2,9 min) | 8,0 % | 8,5 % | 5,9 % |
| Tiempo por token de salida | 36 ms | 12 ms | 12 ms |

Precisión en nombres: 191 frases que contienen 724 nombres, cada una leída por dos voces sintéticas no usadas en entrenamiento y con frases no vistas en entrenamiento. Porcentaje de nombres escritos correctamente (mayor es mejor).

| Grupo | v1 | v2 |
|---|---|---|
| Todos los nombres | 67,7 % | 80,4 % |
| Términos de desarrollo e IA (Claude Code, Supabase, MLX, PyTorch…) | 70,5 % | 86,4 % |
| Herramientas de agentes, finanzas, términos académicos | 80,0 % | 91,0 % |
| Nombres de octubre–noviembre de 2026 (Gemini 4, Kimi K3.1, Lightpanda…) | 51,4 % | 61,3 % |

Otras métricas reportadas: en 48 puntos donde v1 y los modelos entrenados difieren y lo dicho es claro, v1 acierta 18 y v2 acierta 33. Los clips cortos de prueba provienen de particiones de test de corpus públicos similares a los datos de entrenamiento, por lo que la mejora esperada en habla distinta a esos corpus es menor.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,2 GB de pesos (decoder 8 bits + encoder float16). En Apple Silicon se ejecuta en la GPU unificada mediante MLX.
- Hardware objetivo: Macs con Apple Silicon y 16 GB de memoria o más, según la model card (el modelo se midió en un M3 Max).
- GPU de consumo: no se documenta soporte para GPUs NVIDIA ni CUDA; la librería es mlx, específica de Apple Silicon. No hay datos de ejecución en consumer GPU de NVIDIA.
- Opciones de despliegue: MLX (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12 ms por token de salida en M3 Max, aproximadamente 3 veces más rápido que el modelo base en float16 (36 ms por token). El dictado decodifica token a token, por lo que la cuantización a 8 bits reduce a la mitad la lectura de memoria por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| ThunderTalk ASR 0.6B | 397,8 M | zh, en, mixto | no disponible | thundertalk-model-license (restrictiva) | Hugging Face, MLX | Fine-tuning de Qwen3-ASR-0.6B, cuantizado a 8 bits, 12 ms/token |
| Qwen3-ASR-0.6B | ~0,6 B (según nombre) | no disponible en la información | no disponible | Apache 2.0 | Hugging Face | Modelo base; 8,7 % de error de tokens y 36 ms/token en la prueba de ThunderTalk |
| ThunderTalk ASR v1 | 397,8 M | zh, en, mixto | no disponible | thundertalk-model-license | Hugging Face (rama main) | Primera release a 8 bits; 8,0 % de error de tokens y 67,7 % en nombres |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper) en la información proporcionada, por lo que la comparación se limita al modelo base y a la versión previa del propio modelo.

## Limitaciones y advertencias

- Sesgos y dominio: el modelo está entrenado para dictado en chino, inglés y mezcla de ambos; no se documenta comportamiento en otros idiomas.
- Nombres no vistos: un nombre que el modelo nunca ha visto sigue fallando a menudo (51–57 % de acierto en el grupo más reciente antes de entrenarlo). En la app se mitiga con hotwords y "Names on screen", pero fuera de ella esa cobertura no existe.
- Riesgo de alucinación en la transcripción: la model card reporta que a fuerza de fusión completa el modelo empieza a "oír" palabras inglesas en chino puro; se eligió 0,7 para evitarlo, pero el fenómeno existe en el espacio de variantes.
- Evaluación limitada: las métricas provienen de 44 grabaciones y de voces sintéticas para nombres; los clips cortos son de corpus similares al entrenamiento, por lo que la ganancia en habla real distinta puede ser menor.
- Longitud de contexto: no disponible; las pruebas cubren clips de hasta 4,4 minutos, pero no se especifica el límite técnico.
- Licencia restrictiva: uso gratuito para fines personales, educativos, de investigación y no comerciales, para organizaciones sin ánimo de lucro y dentro de la app ThunderTalk para empresas con menos de 250 empleados y menos de 10 millones de dólares de ingresos anuales. Las empresas grandes que lo usen en el trabajo, lo integren en un producto comercial, lo ofrezcan como servicio alojado o API, o lo redistribuyan comercialmente necesitan una licencia por escrito (song@entropinia.com). Es obligatorio dar crédito a ThunderTalk al compartir el modelo o algo construido con él.
- Dependencia de plataforma: la librería es MLX, específica de Apple Silicon; no hay evidencia de despliegue en CUDA ni en otras plataformas.
- Producción: al ser un modelo pequeño (397,8 M de parámetros) y especializado en dictado, no debe usarse como sistema ASR general de alta precisión sin validación en el dominio concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oulasong/ThunderTalk-ASR-0.6B
- Repositorio de la app ThunderTalk: https://github.com/realAllenSong/ThunderTalk
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia del modelo: LICENSE (en el repositorio de Hugging Face)
- Licencia del modelo base Qwen: LICENSE-Qwen (en el repositorio de Hugging Face)
