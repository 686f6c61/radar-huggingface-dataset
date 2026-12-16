# ntc-ai/krea2-particle-sliders

## Resumen

Krea2 Particle Sliders es un conjunto de adaptadores LoRA para el modelo de difusion text-to-image Krea2, desarrollado por el usuario ntc-ai sobre el checkpoint base jimmycarter/krea2-turbo-bbox. Se trata de adaptadores de atencion ordinarios (attention LoRAs) que aplican estilos o transformaciones visuales calibradas ("Final Boss" y "Eldritch") sobre las imagenes generadas por el modelo base, funcionando como "sliders" o deslizadores visuales que se activan con strength 1.

El repositorio incluye versiones originales de rango 16 y destilaciones comprimidas de rango 8, disenadas para ofrecer el mismo efecto calibrado con menor huella de parametros. Las LoRAs se entrenaron directamente como adaptadores lineales y las versiones destiladas comprimen esos adaptadores. El conjunto esta orientado a ComfyUI y a la libreria diffusers, con pesos en formato safetensors y un tamano de repositorio de 0,7 GB.

Su relevancia radica en que permite modificar atributos visuales concretos (por ejemplo, anadir armadura angular y paneles desgastados a un robot, o reforzar una estetica "eldritch") manteniendo fijos el prompt, la semilla y el sampler, lo que facilita comparaciones reproducibles y control granular del resultado generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de atencion) sobre un modelo de difusion text-to-image Krea2 |
| Parametros totales | No disponible (rango 16 en las LoRAs originales, rango 8 en las destiladas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | krea-2-community-license (licencia "other") |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo consiste en LoRAs de atencion de rango 16 entrenadas directamente como adaptadores lineales sobre el transformer del checkpoint base jimmycarter/krea2-turbo-bbox (concretamente la ruta epoch-14-step-73184/transformer). Las versiones destiladas comprimen esos adaptadores lineales a rango 8, manteniendo el efecto calibrado con strength 1. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que se trata de un adaptador de difusion y no de un modelo de lenguaje.

La innovacion tecnica destacable es el enfoque de "particle sliders": adaptadores que actuan como deslizadores visuales calibrados, comparados con la misma semilla, prompt y sampler entre las variantes Off, On (Original) y Distill. Las imagenes de muestra se generaron a 768 x 768, con 8 pasos, guidance 0 y mu=1.15, sin multiplicador alpha externo, lo que indica que el efecto esta calibrado en el propio adaptador.

## Capacidades

- Generacion de imagenes text-to-image mediante el modelo base Krea2 con las LoRAs aplicadas.
- Modificacion controlada de atributos visuales: la LoRA "Final Boss" anade armadura angular, paneles desgastados y refuerzo mecanico; la LoRA "Eldritch" aplica una estetica de terror cosmico.
- Aplicacion como "slider" visual con strength 1 para el efecto calibrado.
- Compatibilidad con ComfyUI y con la libreria diffusers.
- Soporte de prompts estructurados con regiones delimitadas (bounding boxes, como o[230,80,770,950] o pe:1[220,80,780,950]) gracias al modelo base turbo-bbox.
- Reproducibilidad: mismo prompt, semilla y sampler entre las variantes Off, On y Distill.
- No dispone de capacidades de texto, codigo, matematicas, tool calling, agentes ni vision en el sentido de un modelo de lenguaje; es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Diseno conceptual de personajes y robots: aplicar la LoRA "Final Boss" sobre un prompt de robot de servicio para obtener variantes con armadura y paneles desgastados, manteniendo fija la composicion y la semilla para iterar sobre el diseno.
- Ilustracion de fantasia y videojuegos: usar la LoRA sobre prompts de guerreros o escenarios para reforzar una estetica dramatica con iluminacion y detalle de arte de juego.
- Exploracion de estilos en produccion creativa: comparar variantes Off, On y Distill con la misma semilla para elegir la version que mejor equilibra calidad y coste de inferencia (rango 16 frente a rango 8).
- Integracion en pipelines de ComfyUI: encadenar la LoRA en flujos de trabajo de generacion por lotes para producir series coherentes de imagenes con un atributo visual comun.
- Prototipado rapido con diffusers: cargar el adaptador en scripts de Python para generar imagenes a 768 x 768 en 8 pasos con guidance 0, adecuado para pruebas de concepto de bajo coste.
- Control regional con bounding boxes: combinar la LoRA con prompts que delimitan regiones (o[...] y pe:1[...]) para aplicar el efecto solo a un sujeto concreto dentro de la escena.
- Investigacion sobre adaptadores de difusion: estudiar la compresion de LoRAs de rango 16 a rango 8 y evaluar la fidelidad del efecto destilado frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparaciones visuales cualitativas (Off / On / Distill) con semillas fijas, sin metricas numericas como FID, CLIP score o evaluaciones humanas cuantificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB y las LoRAs se anaden al modelo base, por lo que la VRAM depende principalmente del checkpoint Krea2 completo y de la resolucion (las muestras son de 768 x 768).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Krea2, no especificado en la ficha.
- Opciones de despliegue: ComfyUI y diffusers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponible; las muestras se generaron en 8 pasos con guidance 0, lo que sugiere inferencia rapida, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ntc-ai/krea2-particle-sliders | LoRA sobre Krea2 (text-to-image) | Rango 16 / rango 8 (destilado) | No aplica | Comparaciones visuales cualitativas | krea-2-community-license | Hugging Face (0 descargas, 1 like) |
| jimmycarter/krea2-turbo-bbox | Modelo base Krea2 (text-to-image) | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Otras LoRAs para Krea2 | Adaptadores de difusion | No disponible | No aplica | No disponible | Variable | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la informacion proporcionada solo identifica el modelo base jimmycarter/krea2-turbo-bbox como referencia directa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un adaptador de difusion, hereda los sesgos del modelo base Krea2.
- Riesgo de alucinacion: no aplica en el sentido de un modelo de lenguaje, pero la generacion de imagen puede producir artefactos o detalles inconsistentes, especialmente con strength distinto de 1.
- Limitaciones de contexto o idioma: solo soporta ingles (en); los prompts en otros idiomas no estan garantizados.
- Restricciones de licencia: la licencia krea-2-community-license ("other") puede imponer condiciones para uso comercial; es necesario consultar el PDF de licencia antes de desplegar en produccion.
- Caveats para produccion: el efecto esta calibrado para strength 1; valores distintos pueden degradar el resultado. Las versiones destiladas de rango 8 pueden diferir ligeramente del original de rango 16. El repositorio tiene 0 descargas y 1 like, lo que indica un modelo muy reciente y sin validacion comunitaria amplia.
- Dependencia del modelo base: el adaptador requiere el checkpoint jimmycarter/krea2-turbo-bbox (epoch-14-step-73184/transformer) para funcionar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/ntc-ai/krea2-particle-sliders
- Modelo base: https://huggingface.co/jimmycarter/krea2-turbo-bbox
- Licencia (PDF): https://huggingface.co/ntc-ai/krea2-particle-sliders/resolve/main/KREA2-LICENSE.pdf
- Muestra comparativa (Final Boss, robot en patio lluvioso): https://huggingface.co/ntc-ai/krea2-particle-sliders/resolve/main/assets/final-boss-photo-rainy-yard-robot-seed-31415.jpg
- Muestra comparativa (Final Boss, puente volcanico): https://huggingface.co/ntc-ai/krea2-particle-sliders/resolve/main/assets/final-boss-heldout-bridge.jpg
