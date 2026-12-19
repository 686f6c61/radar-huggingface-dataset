# Zyphra/ZONOS3-Mini

## Resumen

ZONOS3-Mini es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por Zyphra, diseñado para ofrecer voz natural y clonación de voz de alta fidelidad con solo 100 millones de parámetros activos. Su principal propuesta de valor es la eficiencia: puede ejecutarse en tiempo real en teléfonos, portátiles y directamente en el navegador mediante WebGPU, sin necesidad de servidor ni instalación.

El modelo destaca por su amplio soporte multilingüe (43 idiomas, incluyendo español, inglés, francés, alemán, mandarín, hindi y árabe, entre otros) y por sus capacidades de control fino sobre la generación: clonación de voz a partir de una muestra de audio, diseño de personajes ajustando edad, acento y textura vocal, y control de emoción, ritmo y entonación a nivel de palabra individual.

Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y GGUF, y está integrado en la librería `transformers` de Hugging Face (bajo la clase `Zonos3MiniForConditionalGeneration`) y en la librería propia `zonos3`. El checkpoint incluye 27 voces predefinidas en formato safetensors. La relevancia actual radica en que combina clonación de voz de alta calidad con un tamaño lo suficientemente pequeño para despliegue en el borde (edge) y en navegador, algo poco común en modelos TTS de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz; se infiere arquitectura tipo transformer/autorregresiva por el uso de `ForConditionalGeneration`, pero no se detalla en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | 100 millones (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); no se detallan niveles específicos |
| Idiomas soportados | 43 idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, griego, sueco, danés, noruego, finés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, ruso, ucraniano, turco, árabe, hebreo, georgiano, chino mandarín, japonés, coreano, vietnamita, indonesio, malayo, tailandés, tagalo, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí, odia y urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un modelo de síntesis de voz con 100 millones de parámetros activos y que se integra en `transformers` mediante la clase `Zonos3MiniForConditionalGeneration`. El uso de esta clase sugiere un diseño de tipo generación condicional (probablemente autorregresivo sobre códigos de audio), pero no se especifican detalles como el tipo de tokenizador de audio, la estructura de capas o si emplea mecanismos de atención lineal o decodificación especulativa.

Tampoco se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo lee texto normalizado (números, fechas, monedas y unidades convertidos a palabras) mediante la librería `zyphra_textnorm`, lo que indica un pipeline de preprocesamiento específico por idioma. El checkpoint incluye 27 voces predefinidas almacenadas como safetensors, cada una con los códigos de un clip de referencia, lo que sugiere que la clonación de voz se basa en la codificación de audio de referencia.

## Capacidades

- Síntesis de voz (text-to-speech) natural y fiable en 43 idiomas.
- Clonación de voz a partir de una muestra de audio (voice cloning).
- Diseño de personajes ajustando edad, acento y textura vocal.
- Control de emoción, ritmo y entonación a nivel de palabra individual.
- Ejecución en tiempo real en teléfonos, portátiles y navegador (WebGPU).
- Normalización de texto integrada (números, fechas, monedas, unidades) mediante `zyphra_textnorm`.
- 27 voces predefinidas incluidas en el checkpoint.
- Integración con `transformers` y con la librería `zonos3`.
- Disponible como servicio alojado en Zyphra Cloud.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada más allá de la muestra de referencia para clonación.

## Casos de uso

- **Asistentes de voz en dispositivos móviles**: el modelo puede ejecutarse en tiempo real en teléfonos gracias a sus 100 millones de parámetros activos y su soporte WebGPU, lo que permite integrar síntesis de voz local sin depender de la nube y con baja latencia.
- **Audiolibros y narración**: con control de emoción, ritmo y entonación a nivel de palabra, el modelo permite generar narraciones expresivas y ajustar la entrega de cada frase, adecuado para producción de audiolibros y contenido narrado.
- **Videojuegos y doblaje de personajes**: la clonación de voz y el diseño de personajes (edad, acento, textura vocal) permiten crear voces únicas para NPCs y diálogos dinámicos sin grabar actores de voz para cada personaje.
- **Atención al cliente automatizada**: el soporte de 43 idiomas y la clonación de voz permiten desplegar agentes de voz multilingües con una voz de marca consistente, ejecutándose localmente o mediante Zyphra Cloud.
- **Accesibilidad y lectura de texto**: el modelo puede convertir texto en voz para personas con discapacidad visual o como complemento de lectores de pantalla, con la ventaja de funcionar en el navegador sin instalación.
- **Generación de contenido multilingüe**: para creadores de contenido que necesitan locuciones en varios idiomas (por ejemplo, español, inglés, mandarín, hindi), el modelo cubre 43 idiomas con una sola arquitectura.
- **Prototipado rápido de voces**: los estudios de doblaje y desarrolladores pueden clonar voces y ajustar parámetros de entrega para validar conceptos antes de contratar grabaciones profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un blog post y a un artículo en arXiv (2611.16525) para detalles de evaluaciones, pero los datos concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. El modelo tiene 100 millones de parámetros activos y el tamaño del repo es de 35,3 GB (lo que incluye pesos, voces y posiblemente múltiples formatos). La model card indica que se ejecuta en tiempo real en teléfonos, portátiles y navegador, lo que sugiere requisitos de memoria moderados, pero no se especifica una cifra concreta.
- **GPU recomendadas**: no se detallan modelos específicos. El soporte de WebGPU implica compatibilidad con GPUs de navegador; el despliegue local en portátiles y teléfonos sugiere que funciona en hardware consumer.
- **Cabe en GPU consumer**: sí, según la model card (teléfonos y portátiles), aunque no se especifican modelos concretos como RTX 4090.
- **Opciones de despliegue**: `transformers` (con `Zonos3MiniForConditionalGeneration`), librería `zonos3`, GGUF (compatible con llama.cpp/Ollama, aunque no se confirma explícitamente), WebGPU en navegador (Zonos Voice Studio y Lite), y Zyphra Cloud como servicio alojado.
- **Latencia y throughput estimados**: no disponible. La model card afirma ejecución en tiempo real, pero no proporciona cifras de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (TTS de código abierto con clonación de voz y despliegue en el borde), se podría comparar con modelos como XTTS de Coqui, Bark de Suno o Kokoro, pero no hay datos de benchmarks ni especificaciones de esos modelos en la información disponible para realizar una comparativa rigurosa.

| Modelo | Parámetros activos | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Mini | 100 M | 43 | Apache 2.0 | safetensors, GGUF | Hugging Face, Zyphra Cloud, navegador |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible, pero al ser un modelo TTS multilingüe entrenado con datos de voz, es probable que presente sesgos de acento, género y prosodia según la lengua y la voz de referencia.
- **Riesgo de alucinación**: en TTS, el riesgo se manifiesta como pronunciaciones incorrectas, entonación inadecuada o artefactos de audio, especialmente en idiomas con menos datos o en texto no normalizado. La model card recomienda usar `zyphra_textnorm` para normalizar números, fechas y unidades.
- **Limitaciones de contexto o idioma**: aunque soporta 43 idiomas, no se especifica la calidad relativa por idioma ni el rendimiento en lenguas de bajos recursos (por ejemplo, odia, malabar o urdu). La longitud de contexto no está disponible.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y aviso de licencia.
- **Caveats para producción**: el tamaño del repo (35,3 GB) es elevado para un modelo de 100 M de parámetros activos, lo que sugiere que incluye múltiples artefactos (voces, formatos GGUF, etc.) y puede complicar el despliegue. No se detallan requisitos de VRAM ni latencia, lo que dificulta la planificación de infraestructura. La dependencia de `zyphra_textnorm` para la normalización de texto añade una dependencia externa al pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Zyphra/ZONOS3-Mini
- Artículo arXiv: https://arxiv.org/abs/2611.16525
- Repositorio GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Blog post: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- Zonos Voice Studio (navegador): https://zyphra.com/zonos3-mini/localplayground#cast
- Zonos Voice Studio Lite: https://zyphra.com/zonos3-mini/localplayground/lite
- Librería `zyphra-textnorm`: https://pypi.org/project/zyphra-textnorm/
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
- Lista de voces: https://huggingface.co/Zyphra/ZONOS3-Mini/blob/main/voices/voices.json
