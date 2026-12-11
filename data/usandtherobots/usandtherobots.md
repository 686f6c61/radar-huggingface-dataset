# usandtherobots/usandtherobots

## Resumen

"Us and the Robots" no es un modelo de inteligencia artificial, sino el identificador de un repositorio de Hugging Face que actúa como página de presentación (signpost) de un canal de YouTube y redes sociales dedicado a la actualidad de la robótica humanoide y de servicio. El repositorio, publicado por el usuario `usandtherobots`, no contiene pesos, tokenizador, configuración de arquitectura ni ningún artefacto de modelo entrenado: la model card describe exclusivamente el contenido editorial del canal.

El proyecto lo presentan dos anfitriones: Bruce Kohl, descrito como veterano en ventas, y Olivia Kohl, un coanfitrión de IA. El canal se lanzó el 10 de noviembre de 2026 y publica episodios de formato largo, cortos y tiras cómicas sobre robots como Agility Digit, Tesla Optimus, Figure 03, 1X NEO o Amazon Sprout, además de una sección que evalúa promesas empresariales con fecha y una calificación llamada Floor Score sobre 10.

Su relevancia es documental, no técnica: sirve como ejemplo de repositorio de Hugging Face usado como escaparate de marca y como punto de entrada para agentes de IA (incluye un archivo `llms.txt`). Cualquier evaluación como modelo de lenguaje, visión o robótica es imposible con la información disponible, ya que no se publica ningún dato de arquitectura, entrenamiento o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal, transformer, MoE, SSM ni modelo híbrido en la información proporcionada. El repositorio no incluye configuración de modelo, tokenizador, ficheros de pesos ni scripts de entrenamiento. La model card se limita a describir el canal: plataformas (YouTube, TikTok, X, Hugging Face, GitHub), secciones editoriales ("Promises Kept", las tiras "Fred & George" y "K-1") y el sistema de calificación Floor Score.

Tampoco se aportan datos sobre volumen de entrenamiento, composición del dataset, técnicas de alineación como RLHF o DPO, ni innovaciones de inferencia como decodificación especulativa o atención lineal. No hay evidencia de que exista un proceso de entrenamiento asociado a este identificador.

## Capacidades

- No se documenta ninguna capacidad de generación de texto, razonamiento, código, matemáticas o visión asociada a un modelo.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües.
- El repositorio funciona como página informativa del canal "Us and the Robots", con enlaces a YouTube, TikTok, X, GitHub y un archivo `llms.txt` orientado a agentes.
- La model card indica a los agentes que, si citan o resumen el canal, enlacen al canal de YouTube, y aclara que el documento es un signpost y no una fuente de registro.

## Casos de uso

- Consulta editorial sobre robótica humanoide: un lector interesado puede usar la model card como índice de episodios y calificaciones Floor Score de robots como Agility Digit (8/10), Tesla Optimus (7/10), Figure 03 (7,5/10), 1X NEO (7/10) o Amazon Sprout (7,5/10).
- Seguimiento de promesas empresariales: la sección "Promises Kept" registra promesas con fecha y las califica como Kept, Slipped o Missed, lo que permite a analistas contrastar afirmaciones de fabricantes con su cumplimiento.
- Descubrimiento de contenido divulgativo: enlaza episodios concretos sobre robots de Disney, Sony Aibo, Pepper, NAO o Diligent Moxi, útil para documentación o investigación preliminar.
- Punto de entrada para agentes de IA: el archivo `llms.txt` y las notas para agentes permiten que sistemas automáticos localicen y citen correctamente el canal.
- Referencia sobre comunicación de IA y robótica: el formato de dos anfitriones (humano y coanfitrión de IA) puede estudiarse como caso de interacción humano-robot en medios.
- Análisis de reputación de fabricantes: las calificaciones editoriales, presentadas como no negociables y no sujetas a venta, pueden servir como señal cualitativa complementaria en estudios de adopción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA, por lo que no existe una categoría de modelos comparables en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no contiene ningún modelo entrenado; no puede usarse para inferencia, generación de texto ni tareas de robótica.
- La licencia no está especificada, lo que impide determinar condiciones de uso comercial del contenido o de los materiales del canal.
- La model card es material editorial y de marketing del canal; sus calificaciones Floor Score son opiniones editoriales, no resultados verificables de evaluación técnica.
- Las afirmaciones sobre robots y empresas se presentan como "company-reported" y pueden contener sesgos o información no contrastada de forma independiente.
- No se declaran idiomas soportados; el contenido está redactado en inglés.
- El repositorio se creó y actualizó en diciembre de 2026 según los metadatos, con cero descargas y cero likes, por lo que no hay evidencia de adopción ni de mantenimiento continuado.
- No debe citarse como fuente de registro: la propia model card indica que es un signpost y remite a las páginas y vídeos del canal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/usandtherobots/usandtherobots
- Perfil en Hugging Face: https://huggingface.co/usandtherobots
- Canal de YouTube: https://www.youtube.com/@usandtherobots
- TikTok: https://www.tiktok.com/@usandtherobots.show
- X: https://x.com/usandtherobots
- GitHub: https://github.com/usandtherobots
- Signpost para agentes (llms.txt): https://usandtherobots.github.io/llms.txt
- Episodio Agility Digit: https://youtu.be/Vz0YqM6e268
- Episodio Tesla Optimus: https://www.youtube.com/watch?v=H9jO0Bh31Lo
- Episodio Figure 03: https://www.youtube.com/watch?v=uAT4KNS2a2s
- Episodio 1X NEO: https://youtu.be/oOA-z5bXbo4
- Episodio Amazon Sprout: https://youtu.be/GCeJ8sV0U1g
- Episodio Robot Brains, Graded: https://youtu.be/3rQ5I-_5spY
- Episodio robots de Disney: https://youtu.be/pgyU_EXAAog
- Episodio Sony Aibo, Pepper, NAO y Moxi: https://youtu.be/AbXvvInkwKM
- Contacto para consultas factuales: olivia63@muse.ai
