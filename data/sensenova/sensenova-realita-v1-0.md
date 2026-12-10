# sensenova/SenseNova-Realita-V1.0

## Resumen

SenseNova-Realita V1.0 es un modelo de generación conjunta de audio y vídeo en tiempo real desarrollado por SenseTime (organización sensenova). A partir de una única imagen de referencia de un personaje, el modelo produce vídeo con habla sincronizada, guiado mediante texto (prompts globales y de movimiento por segmentos) o mediante audio de conducción. Está construido como un fine-tune sobre MiniMax-H3, del que reutiliza componentes compartidos y sobre el que añade un transformer específico de Realita.

El modelo resuelve el problema de generar avatares parlantes de forma continua y en streaming: genera audio y vídeo fragmento a fragmento (chunk a chunk), donde cada fragmento se apoya en el flujo generado hasta el momento y sigue el prompt de movimiento activo. Con cuatro pasos de denoising por fragmento y 24 fps, permite cambiar de instrucción de movimiento cada 17 fotogramas, lo que habilita interacciones con latencia baja (el ejemplo de la model card reporta 0,71 s entre prompts).

Es relevante porque aborda dos casos que suelen fallar en los modelos de avatar: el cambio dinámico de instrucciones durante una secuencia larga y la coherencia de identidad a lo largo de sesiones extensas (la model card muestra una ejecución de 24 horas con un mismo personaje). El repositorio pesa 144 GB e incluye pesos en safetensors para la librería diffusers, con soporte de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para generación conjunta de audio y vídeo, construido sobre MiniMax-H3 (transformer Realita específico más componentes compartidos de MiniMax-H3) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (generación por fragmentos en streaming continuo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | no disponible (el código de inferencia se publica bajo Apache-2.0; la licencia de los pesos no se especifica) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Realita se apoya en MiniMax-H3 como modelo base y añade un transformer propio bajo el directorio `transformer_realita/`, que se combina con los componentes compartidos de MiniMax-H3 incluidos en el checkpoint. La generación es autorregresiva a nivel de fragmento: cada chunk de audio y vídeo se construye sobre el flujo previo y respeta el prompt de movimiento vigente en ese instante. La inferencia en streaming se consigue con cuatro pasos de denoising por fragmento, y el modelo opera a 24 fps, de modo que las instrucciones de movimiento pueden actualizarse cada 17 fotogramas.

El modelo admite tres modos de generación según cómo se controle la voz: Ref2VA (sin audio de entrada, el texto describe la voz y el modelo genera habla y vídeo), RefA2V (audio de conducción que fija palabras y sincronización, y el modelo anima el personaje para ajustarse) y RefA2VA (audio de referencia que aporta las características vocales mientras el texto define las nuevas líneas). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación conjunta de vídeo y audio con sincronización labial a partir de una imagen de referencia del personaje.
- Generación de habla a partir de texto, con la voz descrita en el prompt (modo Ref2VA).
- Animación guiada por audio de conducción, con sincronización de palabras y tiempos (modo RefA2V).
- Clonación de características vocales a partir de un audio de referencia, con texto nuevo (modo RefA2VA).
- Control de movimiento por segmentos mediante prompts que pueden cambiar durante la secuencia.
- Generación en streaming con latencia baja entre cambios de prompt (0,71 s en el ejemplo reportado).
- Coherencia de identidad a largo plazo en ejecuciones prolongadas (ejemplo de 24 horas con un mismo personaje).
- Soporte de inglés y chino.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo generativo multimedia, no un LLM de propósito general.

## Casos de uso

- Avatares para atención al cliente: un personaje generado desde una imagen corporativa puede mantener conversaciones habladas en tiempo real, con cambio de instrucciones de movimiento según el turno de la conversación, gracias a la generación por fragmentos y a la latencia baja entre prompts.
- Presentadores virtuales de formato largo: la coherencia de identidad demostrada en ejecuciones de 24 horas permite emitir programas continuos con un mismo personaje sin deriva visual.
- Doblaje y localización de vídeo: en modo RefA2V, el audio de conducción fija palabras y tiempos y el modelo anima al personaje para ajustarse, lo que sirve para adaptar contenido hablado a otro idioma manteniendo la sincronización.
- Clonación de voz para formación corporativa: en modo RefA2VA, una grabación de referencia aporta las características vocales y el texto define nuevas líneas, útil para generar material formativo con la voz de un locutor autorizado.
- Creación de contenido para redes sociales: generación de clips de un personaje con instrucciones de movimiento que cambian cada 17 fotogramas, adecuada para secuencias con acciones variadas y ritmo rápido.
- Prototipado de experiencias interactivas: la generación en streaming permite integrar el modelo en demos donde el usuario introduce instrucciones de movimiento en vivo y observa la respuesta en uno o dos fragmentos.
- Previsualización de personajes en producción audiovisual: a partir de un concept art se puede evaluar cómo se mueve y habla el personaje antes de invertir en captura de movimiento o animación tradicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas operativas cualitativas: 0,71 s entre prompts, 24 fps y cambio de prompt de movimiento cada 17 fotogramas, además de una demostración de 24 horas con un mismo personaje.

## Requisitos de hardware

- La configuración por defecto del runtime nativo emplea cuatro GPUs NVIDIA Hopper en un solo nodo.
- Entorno de referencia: Linux, Python 3.11.13, CUDA 12.6, PyTorch 2.13.0 y FlashAttention-3.
- VRAM estimada por GPU: no disponible; el checkpoint completo ocupa 144 GB, por lo que el despliegue requiere múltiples aceleradores de gama alta.
- No se documenta que quepa en GPUs de consumo (RTX 4090 y similares); el requisito declarado son GPUs Hopper (H100/H200).
- Opciones de despliegue: runtime nativo del repositorio de inferencia (`torchrun` con `nproc_per_node=4`) y ecosistema diffusers para carga de pesos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 24 fps de salida y cuatro pasos de denoising por fragmento; el resto de cifras no está disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia contextual, el propio modelo se construye sobre MiniMax-H3, que actúa como base y cuyos componentes comparte, pero no se aportan métricas que permitan contrastar rendimiento, contexto o calidad frente a alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SenseNova-Realita V1.0 | no disponible | no disponible | no disponible (código Apache-2.0) | Hugging Face, diffusers |
| MiniMax-H3 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de avatar parlante | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia de los pesos no está especificada; antes de un uso comercial es imprescindible verificar los términos en el repositorio, ya que la licencia Apache-2.0 indicada se refiere únicamente al código de inferencia.
- Solo se declaran inglés y chino; no hay evidencia de soporte para castellano ni otros idiomas.
- El modelo base MiniMax-H3 por sí solo no basta para ejecutar Realita: es necesario el transformer específico incluido en el checkpoint.
- El requisito de cuatro GPUs Hopper limita el despliegue a infraestructura de gama alta y encarece la experimentación.
- Riesgo de alucinación visual y de artefactos en la sincronización labial, especialmente en secuencias largas o con prompts de movimiento muy frecuentes; la model card enlaza una documentación de casos de fallo en el cambio de prompts.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al generar rostros y voces, existe riesgo de suplantación de identidad y de uso no consentido de la imagen o la voz de personas.
- No se dispone de información sobre cuantizaciones, por lo que las opciones de reducir requisitos de memoria no están documentadas.
- La fecha de creación del repositorio (2026-12-02) y el contador de descargas (0) indican un lanzamiento muy reciente, con ecosistema y comunidad aún sin consolidar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Página del producto: https://www.sensenova.ai/realita
- Galería de demos: https://www.sensenova.ai/realita#more-demos
- Repositorio de código: https://github.com/OpenSenseNova/SenseNova-Realita
- Guía de inicio rápido: https://github.com/OpenSenseNova/SenseNova-Realita#-quick-start
- Documentación de cambio de prompts y casos de fallo: https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/docs/prompt_switching.md
- Configuración de inferencia por defecto: https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/configs/inference.yaml
- Licencia del código: https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/LICENSE
- Colección de modelos: https://huggingface.co/collections/sensenova/sensenova-realita
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio LightX2V: https://github.com/ModelTC/LightX2V
- Producto NIA: https://nia.sensetime.com/
