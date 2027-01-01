# Rupert-Griffin12/Naidan-US-Campus-sportmale

## Resumen

Naidan-US-Campus-sportmale es un LoRA para generación de imagen texto-a-imagen (pipeline `text-to-image`) desarrollado por el usuario Rupert-Griffin12, dentro de su serie Naidan de estilos y personajes. El adaptador está entrenado sobre el modelo base Krea 2 y se especializa en la estética del atleta masculino de instituto y universidad estadounidense: uniformes de béisbol, fútbol americano con hombreras, lucha con singlet, lacrosse, hockey, rugby y remo, además de escenas de campus, fraternidades y ropa universitaria.

El repositorio contiene un único archivo de pesos en formato safetensors de 228,6 MB, etiquetado como `diffusion-single-file` y distribuido con licencia `mitnc-1.0` (declarada como `other` en los metadatos). Se activa con la palabra clave `americanstudentmale` y está pensado para ejecutarse en ComfyUI u otros runners compatibles con LoRA de difusión. Su relevancia es acotada: es un adaptador de nicho, con 18 descargas y 1 like en el momento de la consulta, útil para flujos de generación de retratos deportivos y escenas de campus con control de peluquería, tono de piel, colores de uniforme y dorsales.

No es un modelo de lenguaje ni un LoRA de identidad fija: la model card indica explícitamente que las caras, peinados y colores pueden variar manteniendo la apariencia general de atleta de campus estadounidense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusión sobre el modelo base Krea 2 (no se detalla la arquitectura interna del base) |
| Parametros totales | no disponible (el archivo pesa 228,6 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imagen) |
| Tipos de cuantizacion | no se documentan cuantizaciones del LoRA; los ejemplos usan el checkpoint base en fp8 (`darkbeast3_krea2_fp8`) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (campo `license: other` en metadatos) |
| Formato de pesos | safetensors (archivo único, `diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) para un modelo de difusión texto-a-imagen, en concreto sobre Krea 2. El repositorio no publica la arquitectura del modelo base, el número de parámetros del LoRA, el rango de las matrices de baja dimensión ni la composición del dataset de entrenamiento. El nombre del archivo (`US_Campus_Sports_epoch_10--v3250897.safetensors`) sugiere un entrenamiento de 10 épocas, aunque no se detallan hiperparámetros ni el número de imágenes utilizadas.

La model card describe la cobertura temática del entrenamiento: estudiantes masculinos de instituto y universidad estadounidenses, uniformes formales de béisbol, quarterbacks y equipamiento con hombreras, singlets y salas de lucha, lacrosse, hockey, rugby, remo, casas de fraternidad, chaquetas varsity y ropa de campus cotidiana, además de control de peinado, color de pelo, tono de piel, color de ojos, colores de uniforme y dorsales. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un adaptador de generación de imagen. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal, que no aplican a este tipo de artefacto.

## Capacidades

- Generación de imagen texto-a-imagen condicionada por el prompt, mediante el modelo base Krea 2 más el LoRA.
- Especialización en atletas masculinos de instituto y universidad estadounidense: béisbol, fútbol americano, lucha, lacrosse, hockey, rugby y remo.
- Control de atributos físicos: peinado, color de pelo, tono de piel, color de ojos y complexión atlética.
- Control de vestuario: uniformes de juego, hombreras y pantalones acolchados de fútbol americano, singlets con ribete, gorras y cascos, chaquetas varsity y ropa de campus.
- Control de escena: campos de béisbol y fútbol americano, salas de lucha, gimnasios, casas de fraternidad y escenas sociales de campus.
- Palabras clave de activación: `americanstudentmale`, con intensidad recomendada de 0,7 a 0,9 y valor inicial de 0,8.
- Formato de prompt recomendado: frase en lenguaje natural precedida de `Caption:`; la model card desaconseja pegar las etiquetas de entrenamiento separadas por comas.
- Soporte de ComfyUI y de flujos compatibles con LoRA de difusión.
- Idiomas de prompt documentados: chino y inglés.
- No es un LoRA de personaje de identidad fija: no mantiene una cara concreta entre generaciones.
- No se documentan capacidades de tool calling, agents, visión, audio ni razonamiento multi-paso, por no ser aplicables a este tipo de modelo.

## Casos de uso

- Retratos deportivos de béisbol: generar imágenes de un jugador universitario con uniforme blanco con ribete navy, pantalón de béisbol, calcetines altos y gorra, sosteniendo un bate de madera junto al dugout. El LoRA está entrenado específicamente en ese uniforme y esa escena.
- Ilustración de fútbol americano: crear retratos de quarterback con hombreras, pantalón acolchado y casco en la mano, con control de colores de equipo y dorsal. La model card incluye un ejemplo completo de prompt para este caso.
- Escenas de lucha: generar imágenes de calentamiento en una sala de lucha escolar con singlet y protector de cabeza, un escenario cubierto explícitamente por el entrenamiento.
- Material para campus y fraternidades: ilustrar escenas sociales universitarias, chaquetas varsity y ropa de campus para proyectos editoriales, merchandising o prototipado visual.
- Prototipado de vestuario y uniformes: variar colores de uniforme, ribetes y dorsales para explorar propuestas de diseño antes de producirlas físicamente.
- Contenido editorial y documental simulado: el LoRA se comporta bien con prompts tipo "candid documentary photograph", útil para maquetas de reportajes o artículos sobre deporte escolar estadounidense.
- Generación de avatares y personajes secundarios: al no fijar una identidad concreta, permite poblar escenas con varios atletas de aspecto coherente sin repetir la misma cara.
- Experimentación en ComfyUI: integrar el LoRA en un pipeline con otros adaptadores (los ejemplos publicados lo combinan con LoRAs adicionales a fuerza 0,8) para composiciones más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El LoRA en sí ocupa 228,6 MB, pero la VRAM real depende del checkpoint base Krea 2 y de la resolución de generación, que no se documentan.
- GPU recomendadas: no disponible. Los ejemplos publicados usan un checkpoint base en fp8 (`darkbeast3_krea2_fp8`), lo que sugiere orientación a GPUs con soporte de fp8, pero no se especifica modelo de GPU.
- Cabe en consumer GPU: no disponible; no se indica VRAM mínima.
- Opciones de despliegue: ComfyUI (etiqueta explícita `comfyui`) y runners compatibles con LoRA en formato safetensors de archivo único (`diffusion-single-file`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput estimados: no disponible. Los únicos parámetros de ejecución publicados son 22 pasos, CFG 1,25 y sampler Euler con schedule simple, con intensidad de LoRA 0,8.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-US-Campus-sportmale | LoRA de difusión texto-a-imagen | Krea 2 | no disponible (228,6 MB) | no aplica | mitnc-1.0 | Hugging Face y Civitai (modelo 2876698, versión 3250897) |
| Alternativas de la misma serie Naidan | LoRA de difusión | Krea 2 u otros | no disponible | no aplica | no disponible | repositorio de Rupert-Griffin12 |
| Otros LoRA de temática deportiva o de campus | LoRA de difusión | diversos | no disponible | no aplica | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables concretos con datos verificables de parámetros, contexto o rendimiento. La comparación se limita a señalar que se trata de un adaptador de nicho dentro de una serie del mismo autor, sin cifras públicas para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: el LoRA está entrenado para una estética muy concreta (atleta masculino blanco de instituto y universidad estadounidense); los ejemplos de la model card describen explícitamente rasgos como "white American male", "fair skin" y "blue eyes", lo que sesga la salida hacia ese arquetipo.
- Riesgo de alucinación: como todo modelo de difusión, puede generar anatomía incorrecta, manos deformes, texto ilegible en uniformes y logotipos inventados. La model card advierte de distorsión de equipamiento con intensidades de LoRA superiores a 1,0.
- Repetición facial: con intensidades altas (por encima de 1,0) puede aumentar la repetición de caras entre generaciones; se recomienda reducir a 0,7 si las caras resultan demasiado similares o la ropa queda excesivamente fija.
- Limitaciones de idioma: solo se documentan chino e inglés para los prompts; no hay garantía de buen comportamiento con prompts en castellano.
- Restricciones de licencia: la licencia es `mitnc-1.0`, enlazada en el repositorio como `LICENSE`, con metadato `license: other`. No se detallan en la información disponible las condiciones exactas de uso comercial; es necesario leer el archivo de licencia antes de usarlo en producción.
- Dependencia del modelo base: el LoRA requiere Krea 2 y no funciona de forma autónoma; los resultados dependen de la versión y cuantización del checkpoint base.
- Formato de prompt: la model card insiste en usar prompts en lenguaje natural con el prefijo `Caption:` y desaconseja pegar las etiquetas de entrenamiento separadas por comas.
- Madurez del artefacto: 18 descargas y 1 like; no hay evidencia pública de validación a gran escala ni de soporte mantenido.
- Contenido sensible: la temática incluye estudiantes de instituto (high school); conviene revisar el uso previsto y las políticas de la plataforma antes de publicar contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-US-Campus-sportmale
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-US-Campus-sportmale/resolve/main/US_Campus_Sports_epoch_10--v3250897.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-US-Campus-sportmale/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-US-Campus-sportmale/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie "People & Wardrobe": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people
- Serie "Campus & sport": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people/people-sport
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2876698
- Versión del modelo en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3250897
- Ficha en Civitai: https://civitai.com/models/2876698?modelVersionId=3250897
- Imágenes de ejemplo en Civitai: https://civitai.com/images/140346894 , https://civitai.com/images/140346884 , https://civitai.com/images/140346887
- Imágenes de ejemplo en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/140346894.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/140346884.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/140346887.jpg
