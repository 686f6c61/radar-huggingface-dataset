# TechnoBaptist/ZONOS3-Mini

## Resumen

ZONOS3-Mini es un modelo de síntesis de voz (text-to-speech) compacto y de código abierto desarrollado por Zyphra, orientado a la generación de habla natural y a la clonación de voz de alta fidelidad con tan solo 100 millones de parámetros activos. Su diseño apunta a la inferencia en tiempo real en dispositivos de consumo, incluidos portátiles, teléfonos y directamente en el navegador mediante WebGPU.

El modelo resuelve el problema de disponer de TTS multilingüe con clonación de voz y control expresivo sin depender de infraestructura en la nube. Permite clonar una voz a partir de una muestra de audio o diseñar un personaje ajustando edad, acento y textura vocal, además de dirigir emoción, ritmo y dicción a nivel de palabra individual.

Su relevancia actual radica en la combinación de licencia Apache 2.0, soporte para 43 idiomas y una huella computacional lo suficientemente pequeña como para ejecutarse localmente en tiempos reales. Los pesos están disponibles en formato safetensors y GGUF, con soporte en la librería `transformers` (clase `Zonos3MiniForConditionalGeneration`) y runtimes nativos y web propios.

## Especificaciones técnicos

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz, librería `zonos3`; codificador de audio a partir de códigos de referencia) |
| Parámetros totales | no disponible |
| Parámetros activos | 100 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (disponible en el repositorio); otras cuantizaciones no disponible |
| Idiomas soportados | 43: en, fr, es, de, it, pt, nl, el, sv, da, no, fi, pl, cs, sk, hu, ro, bg, ru, uk, tr, ar, he, ka, zh, ja, ko, vi, id, ms, th, tl, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su naturaleza de sistema de síntesis de voz que opera sobre texto normalizado y códigos de audio de referencia. El modelo recibe texto que el procesador normaliza previamente (números, fechas, divisas y unidades se expanden a palabras) mediante la librería `zyphra_textnorm`, y genera audio a partir de secuencias de códigos. Los pesos se distribuyen en safetensors junto con ficheros de voces predefinidas (`voices/*.safetensors`), cada uno con los códigos de un clip de referencia.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco consta información sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. El modelo referencia el paper arXiv:2611.16525, que presumiblemente contiene estos detalles.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 43 idiomas.
- Clonación de voz a partir de una muestra de audio de referencia.
- Diseño de voz (voice design): ajuste de edad, acento y textura vocal.
- Control expresivo: emoción, ritmo y dicción dirigidos a nivel de palabra individual.
- Normalización de texto con `zyphra_textnorm` para expandir números, fechas, divisas y unidades en función del idioma.
- Ejecución local en tiempo real en portátiles, teléfonos y mediante WebGPU en el navegador.
- Integración con la librería `transformers` (`AutoProcessor`, `Zonos3MiniForConditionalGeneration`).
- Voces preincluidas: 27 voces en el checkpoint (`voices/voices.json`).
- Acceso hospedado mediante Zyphra Cloud y endpoints compatibles.

## Casos de uso

- Asistentes de voz locales: el modelo puede generar respuestas habladas en tiempo real en el propio dispositivo sin enviar datos a la nube, gracias a sus 100 millones de parámetros activos y a la ejecución vía WebGPU o runtimes nativos.
- Clonación de voz para audiolibros y narración: a partir de una muestra de audio del locutor, se clona su timbre y se generan capítulos completos con control de ritmo y emoción.
- Doblaje en múltiples idiomas: con soporte para 43 idiomas, permite generar pistas de voz en distintos idiomas reutilizando la misma voz de referencia o diseñando variantes por idioma.
- Personajes de videojuegos: la capacidad de diseñar voces ajustando edad, acento y textura, junto con el control de emoción a nivel de palabra, permite crear y dirigir diálogos para personajes sin grabar a actores.
- Atención al cliente y agentes conversacionales: se integra en pipelines de voz (STT + LLM + TTS) para responder al usuario con una voz consistente y natural generada localmente.
- Accesibilidad y lectura de pantalla: la ejecución en navegador con WebGPU permite integrar el modelo en aplicaciones web para leer contenido dinámico en cualquiera de los 43 idiomas soportados.
- Prototipado de interfaces de voz: mediante el playground de Zyphra Voice Studio y su versión Lite se puede evaluar la calidad de clonación y expresividad antes de integrar el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo declara 100 millones de parámetros activos y ejecución en tiempo real en teléfonos y portátiles, lo que sugiere un requisito bajo, pero no se proporcionan cifras concretas de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: sí, según la model card el modelo se ejecuta en tiempo real en teléfonos y portátiles, incluidos navegadores con WebGPU. No se enumeran modelos concretos.
- Opciones de despliegue: `transformers` (con `AutoProcessor` y `Zonos3MiniForConditionalGeneration`), runtimes nativos de Zyphra, WebGPU en navegador (Zyphra Voice Studio y su versión Lite), Zyphra Cloud (endpoints compatibles) y GGUF (formato distribuido en el repositorio, aunque no se detalla el runtime).
- Latencia y throughput estimados: no disponible. La model card afirma ejecución en tiempo real, sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos con los que establecer una comparativa.

## Limitaciones y advertencias

- Riesgo de uso indebido de la clonación de voz: el modelo permite clonar voces sin controles de consentimiento declarados; en producción conviene verificar autorización de la voz de referencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica a la generación de audio, pero puede haber artefactos de pronunciación en textos complejos o idiomas poco representados.
- Normalización de texto obligatoria: el modelo espera texto normalizado; sin `zyphra_textnorm` con el idioma correcto, los números, fechas y unidades pueden leerse de forma incorrecta.
- Limitaciones de idioma: aunque soporta 43 idiomas, no se detalla la calidad relativa por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de las voces preincluidas y de las voces clonadas.
- Repositorio reciente: creado y actualizado el 2027-01-01, descargas y likes a 0; no hay evidencia de validación por parte de la comunidad.
- Alcance del recuento de parámetros sin verificar: el dato de 100 millones de parámetros activos proviene de la model card y no se ha audituado; no debe inferirse el tamaño de los pesos ni la VRAM necesaria a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/ZONOS3-Mini
- Repositorio oficial en Hugging Face (referenciado en la model card): https://huggingface.co/Zyphra/ZONOS3-Mini
- Paper (arXiv:2611.16525): https://arxiv.org/abs/2611.16525
- GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Blog post: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- Zonos Voice Studio: https://zyphra.com/zonos3-mini/localplayground#cast
- Zonos Voice Studio Lite: https://zyphra.com/zonos3-mini/localplayground/lite
- Librería de normalización de texto: https://pypi.org/project/zyphra-textnorm/
- Listado de voces: https://huggingface.co/Zyphra/ZONOS3-Mini/blob/main/voices/voices.json
- Discord: https://discord.gg/gTW9JwST8q
