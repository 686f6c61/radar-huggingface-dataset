# strangelab/Kev-0.8B-Q4_K_M-GGUF

## Resumen

Kev-0.8B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Kev-0.8B, un modelo de decisión especializado en clasificación de intenciones y enrutamiento (routing) de peticiones, desarrollado originalmente por Jared Palmer sobre la base de Qwen3.5-0.8B-Base. Esta versión concreta la publica Strange Lab, que aplica cuantización Q4_K_M con `llama-quantize` b13171 sin reentrenamiento adicional. El modelo no es un asistente conversacional: emite elecciones estructuradas, probabilidades y puntuaciones a través del endpoint `/v1/systemone` de llama.cpp, por lo que su función es decidir entre un conjunto fijo de opciones que el usuario proporciona.

El problema que resuelve es el de la clasificación y el enrutamiento local de bajo coste: dado un texto de entrada y un conjunto de opciones con criterios, el modelo devuelve la opción más probable junto con su probabilidad. Con 752.917.824 parámetros y un fichero de 529,6 MB, está pensado para ejecutarse en local (el autor reporta pruebas en un Apple M4) con latencias medianas de unos 75 ms por petición tras la primera.

Su relevancia actual reside en la eficiencia: ocupa 90 MB menos que Artemis Q6_K y 283 MB menos que Kev Q8_0, manteniendo el mismo número de aciertos que Artemis en el conjunto de prueba de rutas (220 de 240). Está publicado bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B-Base, según la model card); cabeza de decisión incluida en el fichero |
| Parametros totales | 752.917.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificación oficial; el ejemplo de la model card arranca llama-server con `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (este repo); el autor compara también con Q6_K (Artemis) y Q8_0 (Kev oficial) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único, 529.597.984 bytes, SHA-256 `b00b7bbce155aeacd2cfd5c1efdba43e...`) |

## Arquitectura y entrenamiento

El modelo base es Kev-0.8B de Jared Palmer, construido sobre Qwen3.5-0.8B-Base. Esta publicación de Strange Lab es exclusivamente una cuantización: se parte de la conversión BF16 de ggml-org y se aplica `llama-quantize` b13171 con el método Q4_K_M, sin entrenamiento posterior. El fichero GGUF incluye la cabeza de decisión, de modo que el modelo puede emitir directamente elecciones estructuradas y probabilidades sin componentes adicionales.

La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO. Sí menciona que SST5 figura entre las fuentes de entrenamiento del modelo base. La innovación práctica no está en la arquitectura, sino en la interfaz: el endpoint `/v1/systemone` permite plantear preguntas de tipo `choice` con instrucciones y criterios, y el modelo devuelve la opción elegida con su probabilidad (en el ejemplo de la model card, `confirm` con probabilidad 0,959).

## Capacidades

- Clasificación de intenciones en inglés sobre un conjunto fijo de opciones proporcionado por el usuario.
- Enrutamiento de peticiones y tickets a equipos o categorías predefinidas.
- Emisión de elecciones estructuradas con probabilidades y puntuaciones vía `/v1/systemone`.
- Puntuación de sentimiento (la model card reporta evaluación sobre SST5 con pregunta binaria sí/no y puntuación de 0 a 4).
- No soporta peticiones de chat conversacional: el autor indica explícitamente que no puede responder a chat requests.
- No se documentan tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: se define una lista cerrada de equipos o categorías como opciones y el modelo devuelve la ruta más probable con su probabilidad, lo que permite automatizar el triaje y derivar a revisión humana los casos por debajo de un umbral.
- Clasificación de intenciones en asistentes de reservas: el ejemplo de la model card distingue entre reservar, confirmar y cancelar; con 220 aciertos de 240 en las ocho categorías de viajes y reservas de CLINC150, es adecuado para este dominio concreto.
- Moderación o etiquetado de opiniones: la evaluación sobre SST5 (140 aciertos de 160 en la etiqueta binaria positivo/negativo) lo hace utilizable para clasificar sentimiento cuando se necesita una decisión local y rápida.
- Puerta de decisión previa a un LLM mayor: usar Kev Q4 como primer filtro para decidir si una petición requiere un modelo grande, reduciendo coste y latencia en el camino común.
- Despliegue en local o en el borde: con 530 MB y latencias medianas de 75 ms en un Apple M4, encaja en entornos con recursos limitados o requisitos de privacidad donde los datos no deben salir del dispositivo.
- Automatización de flujos con umbral de confianza: al devolver probabilidades, permite fijar umbrales calibrados sobre ejemplos propios antes de automatizar decisiones, tal como recomienda el autor.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados), ejecutados secuencialmente en el mismo Mac con llama.cpp b13171 y un solo slot:

| Metrica | Kev Q4_K_M | Artemis Q6_K | Kev Q8_0 |
|---|---:|---:|---:|
| Tamano del fichero (bytes) | 529.597.984 | 619.809.184 | 812.406.304 |
| Rutas correctas (de 240, CLINC150) | 220 | 220 | 219 |
| Brier loss multiclase (menor es mejor) | 0,15749 | 0,15255 | 0,15285 |
| Error absoluto medio en puntuaciones SST5 (200 reseñas) | 0,71524 | 0,70408 | 0,70649 |
| Etiqueta binaria correcta (de 160, SST5) | 140 | 140 | 141 |
| Tiempo mediano por petición tras la primera | 75 ms | 80 ms | 78 ms |

Además, Q4 y Q8 coincidieron en 232 de 240 peticiones. El conjunto de prueba son 30 peticiones por categoría en ocho categorías de viajes y reservas de CLINC150, y las primeras 40 reseñas por etiqueta de SST5 (excluyendo neutras en la puntuación binaria, con umbral 0,5). El autor advierte que estas muestras no establecen el rendimiento sobre tráfico propio.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 529,6 MB; el tamaño excluye la memoria del runtime, por lo que hay que sumar el overhead de llama.cpp (KV cache y buffers). Con contexto de 4096 y un slot, el consumo total es del orden de pocos GB como máximo.
- GPU recomendadas: no se especifican; el autor valida en Apple M4 (CPU/GPU integrada). Cualquier GPU consumer con 4 GB o más de VRAM debería poder alojarlo.
- Cabe en GPU consumer: sí, con holgura, en cualquier tarjeta con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (versión b13171 o superior, con `llama-server` y el endpoint `/v1/systemone`). No se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: mediana de 75 ms por petición tras la primera en Apple M4 con un slot; el autor indica que los tiempos varían con la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kev Q4_K_M (este) | 752.917.824 | No disponible | Apache 2.0 | GGUF | 220/240 rutas correctas, Brier 0,1575, 529,6 MB |
| Kev Q8_0 | 752.917.824 | No disponible | Apache 2.0 | GGUF | 219/240 rutas correctas, Brier 0,1528, 812,4 MB |
| Artemis Q6_K | No disponible | No disponible | No disponible | GGUF | 220/240 rutas correctas, Brier 0,1525, 619,8 MB |

Las tres variantes son cuantizaciones del mismo modelo base de 0,8B orientadas a decisión. No se dispone de datos de benchmarks frente a clasificadores dedicados de la misma categoría (por ejemplo, modelos BERT pequeños de clasificación de intenciones), por lo que la comparativa se limita a las variantes publicadas por el autor.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte multilingüe.
- No es un modelo conversacional: no responde a chat requests y su salida está restringida a elecciones sobre opciones proporcionadas por el usuario.
- Riesgo de calibración: las probabilidades del Q4 son ligeramente peores que las del Q6 y Q8 (Brier 0,1575 frente a 0,1525 y 0,1528); el autor recomienda revisar umbrales sobre ejemplos propios antes de automatizar decisiones.
- Desacuerdo entre cuantizaciones: Q4 y Q8 difirieron en 8 de 240 peticiones, lo que puede importar en flujos sensibles.
- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinación: no se evalúa como generador de texto libre; al estar restringido a opciones cerradas, el riesgo se traslada a elecciones incorrectas más que a texto inventado.
- Validación limitada: los benchmarks provienen de 240 peticiones de CLINC150 y 200 reseñas de SST5, muestras pequeñas que no garantizan el rendimiento en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B-Base y del modelo Kev original.
- El tamaño del fichero excluye la memoria del runtime; hay que dimensionar el despliegue contando KV cache y buffers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Kev-0.8B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Base del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Conversión BF16 de ggml-org: https://huggingface.co/ggml-org/Kev-0.8B-GGUF
- Variante Artemis Q6_K: https://huggingface.co/turintech/Kev-0.8B-Artemis-GGUF
- llama.cpp release b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
- Dataset CLINC150: https://github.com/clinc/oos-eval
- Dataset SST5: https://huggingface.co/datasets/SetFit/sst5
