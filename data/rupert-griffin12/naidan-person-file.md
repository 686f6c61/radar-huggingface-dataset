# Rupert-Griffin12/Naidan-Person-File

## Resumen
Naidan-Person-File es un LoRA para generación de imágenes por difusión, etiquetado en el repositorio como `diffusion-single-file`, que reproduce un diseño concreto: una ficha o dossier vertical de personaje con titular grande, foto de carné, tabla de datos, caja de notas, barras de estadísticas, una foto espontánea y un pie de página. Lo publica el usuario Rupert-Griffin12 dentro de su serie «Naidan» de interfaces gráficas, y está pensado para usarse en ComfyUI y en flujos basados en checkpoints MOSS Image mediante la palabra de activación `personfileconcept`.

El archivo pesa 148,7 MB y se distribuye como un único safetensors, lo que lo convierte en un adaptador ligero que se carga sobre un modelo base mayor en lugar de un modelo completo. Su interés práctico reside en que tipografía, tablas y etiquetas legibles suelen ser un punto débil de los modelos de difusión, y este LoRA está entrenado específicamente para producir rótulos limpios en chino e inglés sobre la estructura fija de una ficha de identidad.

La versión documentada corresponde al identificador v3426379 y se acompaña de ajustes de ejemplo (checkpoint `pornmasterMoss_v1`, LoRA a fuerza 0,6, 50 pasos, CFG 3, sampler Euler con programación sgm_uniform). El repositorio es pequeño y reciente (creado y actualizado en diciembre de 2026), con 16 descargas y 1 «like», y se publica bajo una licencia propia MITNC-1.0 que excluye a Anthropic y a las partes relacionadas que la propia licencia define.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión de texto a imagen; no disponible la arquitectura del modelo base |
| Parametros totales | No disponible; el archivo de pesos ocupa 148,7 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible; se distribuye como safetensors en precisión de entrenamiento sin cuantizar documentada |
| Idiomas soportados | Chino (`zh`) e inglés (`en`), ambos para renderizado de texto en la imagen |
| Licencia | MITNC-1.0 (licencia propia, «other» en Hugging Face), con exclusión explícita de Anthropic y partes definidas en la sección 2 |
| Formato de pesos | Safetensors, archivo único (`personfileconcept--v3426379.safetensors`) |

## Arquitectura y entrenamiento
El objeto publicado es un LoRA de adaptación de bajo rango, no una red generativa completa: se aplica sobre un checkpoint de difusión (los ejemplos públicos se generaron con `pornmasterMoss_v1`, de la familia MOSS Image) y modifica el comportamiento del modelo base para especializarlo en la composición «ficha de personaje». El repositorio se etiqueta como `diffusion-single-file`, lo que indica empaquetado en un solo archivo de safetensors compatible con cargadores de ComfyUI.

No se ha publicado información sobre el conjunto de datos de entrenamiento, el número de pasos, la resolución de entrenamiento, el rango del LoRA ni si hubo etapas de ajuste adicionales. La model card solo documenta la receta de inferencia observada en las imágenes de ejemplo (fuerza 0,6, 50 pasos, CFG 3, Euler con sgm_uniform), y advierte de que algunas muestras llevaban otros LoRA apilados. Tampoco se detalla el mecanismo por el que el adaptador logra texto legible; el único dato funcional es la estructura fija que se pide en el prompt: titular, foto de carné, tabla de campos, notas, tres o cuatro barras de estadísticas, foto espontánea y pie.

## Capacidades
- Generación de texto a imagen con un diseño de ficha o dossier vertical de estructura fija: titular grande, foto de identidad, tabla de datos, caja de notas, barras de estadísticas y pie de página.
- Renderizado de texto legible en chino e inglés (etiquetas de campos, valores, titulares y notas), con la advertencia de que demasiados campos producen rótulos corruptos.
- Variación de «pieles» o estilos del mismo diseño: expediente de veterano, ficha de luchador, formulario de admisión médica, dossier clasificado, carné de gimnasio, ficha de club de fans, informe de incidentes, cartel de búsqueda, currículum, ficha de ídolo o matrícula de estudiante.
- Control de paleta y esquema de color mediante prompt (beige vintage, gimnasio oscuro, rosa de club de fans, etc.).
- Descripción de la fotografía de identidad (aspecto, edad declarada en el prompt, expresión) y de una segunda fotografía espontánea.
- Barras de estadísticas con porcentajes o valores numéricos.
- No dispone de capacidades de razonamiento, código, tool calling, agentes ni multimodalidad de salida: es un adaptador puramente visual.

## Casos de uso
- Producción de materiales para juegos de rol o narrativa interactiva: generar fichas de personajes ficticios con tabla de atributos, foto de carné y barras de estadísticas, usando la estructura fija del LoRA para evitar tipografía ilegible.
- Maquetas de interfaz y props para videojuegos o cortometrajes: crear expedientes, formularios médicos o informes de incidentes como atrezo digital coherente entre escenas.
- Diseño de material promocional para gimnasios y clubes deportivos: fichas de socio o perfiles de atleta con datos inventados y barras de progreso, variando la paleta para adaptarse a la marca.
- Prototipado de plantillas de currículum o fichas de registro: obtener borradores visuales de una hoja de vida antes de maquetarla en una herramienta real, aprovechando el control del titular y la tabla de campos.
- Creación de contenido para comunidades de fans (fichas de ídolos, carteles de búsqueda, perfiles de club de fans) con estética temática y texto en chino o inglés.
- Ilustración de conceptos para escritura creativa: convertir la descripción textual de un personaje en una ficha visual de referencia antes de generar ilustraciones más detalladas.
- Generación de datos sintéticos de aspecto documental para pruebas de sistemas de OCR o de detección de documentos falsos, siempre que se respete la licencia y se marque claramente el carácter ficticio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta ajustes de inferencia declarados para las imágenes de ejemplo, sin métricas objetivas (FID, CLIP score, precisión de OCR sobre el texto generado ni comparativas cuantitativas).

## Requisitos de hardware
- VRAM estimada: no disponible de forma directa; el LoRA en sí ocupa 148,7 MB, pero la memoria necesaria la determina el checkpoint base sobre el que se carga, no el adaptador.
- GPU recomendadas: no disponibles; cualquier GPU capaz de ejecutar el checkpoint base (familia MOSS Image) en ComfyUI.
- GPU de consumo: el adaptador cabe en cualquier GPU de consumo que ya ejecute el modelo base; no se documentan requisitos propios.
- Opciones de despliegue: cargadores LoRA de ComfyUI (etiqueta `comfyui` en el repositorio) y otros frontends de difusión compatibles con safetensors de un solo archivo.
- Latencia y throughput: no disponibles. La receta de ejemplo emplea 50 pasos con CFG 3, sampler Euler y programación sgm_uniform.
- Comprobación de integridad: el repositorio publica un archivo `SHA256SUMS.txt` con los hashes.

## Comparativa con modelos similares
No se dispone de datos cuantitativos de rendimiento para comparar numéricamente. Sí existen adaptadores hermanos del mismo autor, orientados a otras variantes de diseño documental dentro de la serie «Naidan», y una página de portafolio con el índice completo de la serie.

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Person-File | LoRA de difusión | Ficha o dossier vertical de personaje | MITNC-1.0 | Repo HF, 148,7 MB |
| Naidan-Player-Profile | LoRA de difusión | Página de perfil de jugador | No disponible en la información | Hugging Face (Rupert-Griffin12) |
| Naidan-Dating-Card | LoRA de difusión | Tarjeta de perfil de citas | No disponible en la información | Hugging Face (Rupert-Griffin12) |
| Naidan-GameID | LoRA de difusión | Tarjeta de identidad gamer | No disponible en la información | Hugging Face (Rupert-Griffin12) |
| Naidan-Public | LoRA de difusión | Comparativa de personajes a dos columnas | No disponible en la información | Hugging Face (Rupert-Griffin12) |
| Naidan-Progress | LoRA de difusión | Página de comparación antes/después | No disponible en la información | Hugging Face (Rupert-Griffin12) |

## Limitaciones y advertencias
- Es un adaptador, no un modelo de propósito general: el resultado depende críticamente del checkpoint base y de los parámetros del sampler; no funciona de forma autónoma.
- Riesgo de degradación del texto: la propia model card advierte de que demasiados campos en la descripción tienden a producir rótulos corruptos; recomienda pocos campos precisos en lugar de muchos vagos.
- Dependencia de la palabra de activación: es necesario el token `personfileconcept,` al inicio del prompt y puntuación coherente con los ejemplos para obtener el diseño esperado.
- Confusión con parámetros de ejemplo: la receta documentada usa un checkpoint base de carácter para adultos (`pornmasterMoss_v1`) y algunas muestras tenían otros LoRA apilados, por lo que los resultados pueden no reproducirse con otros checkpoints.
- Riesgo de alucinación tipográfica: los valores numéricos y etiquetas generados no son datos reales y no deben interpretarse como información veraz.
- Sesgos: no se ha publicado ninguna evaluación de sesgos, de sesgo de género en las fotografías de identidad ni de representatividad cultural en el chino y el inglés.
- Licencia restrictiva: MITNC-1.0 excluye explícitamente a Anthropic y a las partes definidas en su sección 2, por lo que no encaja en los marcos de licencia abierta estándar; hay que revisar el archivo LICENSE antes de cualquier uso comercial o en organizaciones afectadas.
- Advertencia de contenido: el modelo base de ejemplo está orientado a contenido para adultos, lo que exige filtros y políticas de uso claras en producción.
- Repositorio muy nuevo y con escasa tracción (16 descargas, 1 like): no hay evidencia de mantenimiento continuado ni historial de versiones.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Person-File
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Person-File/resolve/main/personfileconcept--v3426379.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Person-File/blob/main/LICENSE
- Sumas de verificación SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Person-File/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie «Interfaces»: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces
- Página del modelo en Civitai: https://civitai.com/models/3018066
- Versión en Civitai: https://civitai.com/models/3018066?modelVersionId=3426379
- Imágenes de ejemplo en Civitai: https://civitai.com/images/146664113 · https://civitai.com/images/146664136 · https://civitai.com/images/146664118
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3018066
- Colección de la serie: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
