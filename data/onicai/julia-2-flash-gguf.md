# onicai/Julia-2-Flash-GGUF

## Resumen

Julia-2-Flash-GGUF es la conversión a formato GGUF del modelo SupersonicLabs/Julia-2-Flash, realizada por onicai. Se trata de un modelo de decisión (decision-model) basado en la arquitectura Qwen 3.5, que en lugar de generar texto libre evalúa opciones y devuelve una puntuación de probabilidad sobre cada una de ellas. Según la model card, es la versión reducida de Julia-2 (conserva 20 de sus 24 capas) y está pensada para ejecutarse en portátiles o GPU pequeñas.

El modelo procesa texto e imágenes (pipeline image-text-to-text) y está orientado a tareas de clasificación y enrutamiento: triaje, comprobaciones de políticas, identificación de tipo de documento o análisis de capturas de pantalla. No genera texto ni realiza cálculos. Su relevancia actual radica en que ofrece un modelo de decisión con capacidades multimodales y cuantizaciones que caben en menos de 1 GB (Q8_0 de 990 MB, Q4_K_M de 682 MB), además de variantes específicas para el Internet Computer mediante llama_cpp_canister.

Los pesos completos declarados en los metadatos del Hub son 666.432.959 parámetros (aproximadamente 666 millones), con un tamaño de repositorio de 5,8 GB que incluye todas las variantes de cuantización y el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (20 de las 24 capas de Julia-2), con torre de visión; sin torre de audio en estos archivos |
| Parametros totales | 666.432.959 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue en canister usa `-c 4096`) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M (variantes `canister` y `llama-server`); proyector multimodal `mmproj` en f16 |
| Idiomas soportados | Inglés (en), portugués (pt), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card indica que Julia-2-Flash es la versión pequeña de Julia-2 de Supersonic Labs y que conserva 20 de sus 24 capas. La etiqueta `qwen3_5` identifica la familia arquitectónica subyacente, y el pipeline `image-text-to-text` confirma que incorpora una torre de visión para procesar imágenes junto con texto. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica más destacable es la capa de puntuación de 255 opciones del modelo original: el modelo no genera tokens de texto, sino que asigna probabilidades a un conjunto de opciones por pregunta. Las conversiones GGUF para `llama_cpp_canister` conservan esa capa de puntuación, mientras que las variantes para `llama-server` tienen un límite de 52 opciones por pregunta. El repositorio incluye el script `convert_julia_2.py` para reproducir las conversiones. La model card reporta fidelidad de las cuantizaciones frente al original: Q8_0 coincide en 298 de 299 preguntas de texto (diferencia máxima de probabilidad 0,027) y Q4_K_M en 298 de 299 (diferencia máxima 0,22); en las 16 preguntas de imagen todas las variantes de texto dieron la misma respuesta que el original con el proyector `mmproj` en f16.

## Capacidades

- Clasificación y decisión sobre texto e imágenes: asigna probabilidades a un conjunto de opciones por pregunta (hasta 255 en las variantes `canister`, hasta 52 en `llama-server`).
- Procesamiento multimodal de texto e imágenes (con el archivo `mmproj-Julia-2-Flash-f16.gguf` de 205 MB).
- Triaje y enrutamiento: selección entre opciones predefinidas para clasificar entradas.
- Comprobaciones de políticas y validación de tipo de documento.
- Análisis de capturas de pantalla.
- Soporte multilingüe declarado para inglés, portugués y otros idiomas.
- Integración con `llama.cpp` / `llama-server` y con `llama_cpp_canister` (Internet Computer) a partir de la versión v0.26.0 de este último.
- No genera texto libre ni realiza cálculos aritméticos.
- No soporta audio ni llamadas en directo: la torre de audio no está incluida en estos archivos.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del mensaje y un conjunto de categorías como opciones, y devuelve la probabilidad de cada una para enrutar el ticket al equipo adecuado. La variante Q8_0 (990 MB) permite ejecutarlo en un portátil sin GPU dedicada.
- Comprobación de políticas en flujos de atención al cliente: ante una solicitud (por ejemplo, una devolución), el modelo puntúa opciones como "aprobar", "revisar" o "rechazar" según la política definida, como muestra el ejemplo de la model card con `run_decision_full` y la pregunta `refund`.
- Clasificación de tipo de documento: con el proyector multimodal, el modelo puede recibir una imagen de documento y decidir entre opciones como "factura", "contrato" o "recibo", útil en pipelines de digitalización.
- Análisis de capturas de pantalla: clasificación de pantallas de aplicación o interfaz para detectar estados de error, confirmaciones o tipos de vista en herramientas de soporte o QA.
- Despliegue on-chain en Internet Computer: las variantes `canister` (Q8_0 de 720 MB) se cargan en `llama_cpp_canister` y permiten ejecutar decisiones de hasta 255 opciones dentro de un canister, sin servidor externo.
- Filtrado y moderación previa: puntuar mensajes frente a un conjunto de categorías de riesgo antes de pasarlos a un modelo generativo mayor, reduciendo coste y latencia.
- Enrutamiento en pipelines RAG o de agentes: decidir entre opciones como "buscar en base de datos", "responder directamente" o "escalar a humano" a partir del estado de la conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card original de SupersonicLabs/Julia-2-Flash para benchmarks y límites, y solo reporta métricas internas de fidelidad de la cuantización:

| Archivo | Tamano | Misma respuesta (de 299) | Diferencia maxima | sha256 |
|---|---|---|---|---|
| `Julia-2-Flash-f16.gguf` | 1853 MB | 299 de 299 | 0,001 | `39c5469bb07b76124c028c48cb08c2fc01264ad2945408cacad959102b203a0a` |
| `Julia-2-Flash-Q8_0.gguf` | 990 MB | 298 de 299 | 0,027 | `bec7960ac98d92bf5482b083ebc67d96e21a48f52625c74ebbbe1549e562492f` |
| `Julia-2-Flash-Q4_K_M.gguf` | 682 MB | 298 de 299 | 0,22 | `1ad0e32bad7e6ca1f5d8e87422ee32685b9c7b02741d6b6fd293b3c86eed882f` |
| `Julia-2-Flash-canister-f16.gguf` | 1345 MB | 300 de 300 | 0,0004 | `bd2ee9f12ac319b6d7a2b49a8a50810c87d677efceda4c54f1b77cd0263c2520` |
| `Julia-2-Flash-canister-Q8_0.gguf` | 720 MB | 299 de 300 | 0,027 | `ae6c1b9e6ca2fbe04fbf5fcd8c5c1094dd2ce3e6a8fa4b7f3ea6266140034756` |

Las comparaciones se hicieron con 299 preguntas de texto y 16 preguntas de imagen, ejecutando `llama-server` en CPU frente al runtime original. El proyector multimodal `mmproj-Julia-2-Flash-f16.gguf` (205 MB) dio la misma respuesta que el original en las 16 preguntas de imagen con todas las variantes de texto.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 682 MB (Q4_K_M) y 1853 MB (f16) para los pesos de texto, más 205 MB del proyector multimodal si se usa visión. La variante `canister` Q8_0 ocupa 720 MB.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060). También funciona en CPU, como demuestran las pruebas de la model card con `llama-server` en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente es suficiente y no se requiere A100 ni H100.
- Opciones de despliegue: `llama.cpp` / `llama-server` (archivos sin `canister`), `llama_cpp_canister` v0.26.0 o superior (archivos con `canister`, en Internet Computer). Las variantes `canister` no se cargan en `llama-server` como modelo de decisión.
- Latencia y throughput estimados: no disponibles. El ejemplo de carga en canister usa contexto `-c 4096`, batch `-b 64`, `-ub 64`, `-fa off` y caché K/V en f32.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el propio repositorio cita Julia-2 (modelo completo, 24 capas) como alternativa de mayor tamaño con la misma capa de puntuación de 255 opciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Julia-2-Flash-GGUF | 666 M | No disponible | Apache 2.0 | GGUF en Hugging Face (onicai) |
| Julia-2 (completo) | No disponible (24 capas frente a 20) | No disponible | No disponible | GGUF en Hugging Face (onicai/Julia-2-GGUF) |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es una versión oficial de Supersonic Labs: es una conversión comunitaria de onicai; para benchmarks y límites hay que consultar la model card original.
- No genera texto ni calcula: solo puntúa opciones; no debe usarse como modelo generativo.
- Sin soporte de audio ni llamadas en directo: la torre de audio no está incluida en estos archivos.
- Límite de opciones: máximo 52 opciones por pregunta con `llama-server`, frente a 255 del original. Las variantes `canister` conservan las 255 opciones pero solo procesan texto.
- Las variantes `canister` no se cargan en `llama-server` como modelo de decisión; requieren `llama_cpp_canister` v0.26.0 o superior.
- El estado debe enviarse como texto o como objeto JSON: el runtime original interpreta una lista JSON como partes separadas de texto, imagen y audio, mientras que `llama.cpp` la inserta como JSON en el prompt, lo que altera ligeramente las probabilidades.
- Q4_K_M mueve algunas probabilidades en más de 0,2 respecto al original; para mayor fidelidad se recomienda Q8_0.
- f16 no aporta precisión adicional sobre el original, cuyos pesos ya están cuantizados; está pensado para generar otros tamaños.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un clasificador, el riesgo se traslada a la calibración de las probabilidades sobre opciones.
- Idiomas: soporte declarado para inglés, portugués y multilingüe, sin evaluación detallada por idioma.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onicai/Julia-2-Flash-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-2-Flash
- Julia-2 GGUF (modelo completo): https://huggingface.co/onicai/Julia-2-GGUF
- llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- Release v0.26.0 de llama_cpp_canister: https://github.com/onicai/llama_cpp_canister/releases/tag/v0.26.0
- Script de conversión: `convert_julia_2.py` en el repositorio de Hugging Face
