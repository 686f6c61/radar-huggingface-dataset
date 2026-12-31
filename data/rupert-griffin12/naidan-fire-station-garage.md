# Rupert-Griffin12/Naidan-Fire-Station-Garage

## Resumen

Naidan-Fire-Station-Garage es un LoRA de generación de texto a imagen publicado por Rupert-Griffin12 que modela un escenario concreto: el garaje de un parque de bomberos, con camiones rojos en bahías de líneas amarillas, taquillas con equipos de protección y puertas enrollables. No es un modelo de lenguaje ni un transformer conversacional, sino un adaptador de difusión en formato single-file (safetensors) pensado para cargarse sobre checkpoints base de la familia Krea 2 y MOSS Image, con integración en ComfyUI.

Se distribuye en dos variantes según el checkpoint base: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas con la misma palabra de activación, `firestationgarageconcept`. El repositorio completo ocupa 0,4 GB. El activo es relevante para artistas y equipos de producción visual que necesitan consistencia de escenario entre tomas, con dos configuraciones de cámara documentadas (CCTV elevada y plano a nivel de ojos) y ajustes de muestreo probados.

El modelo está etiquetado para chino (zh) e inglés (en), con licencia `mitnc-1.0` (declarada como "other" con enlace a fichero LICENSE propio). Las descargas son mínimas (19) y las métricas de benchmarks no existen para este tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (checkpoints base Krea 2 y MOSS Image) |
| Parametros totales | no disponible (adaptador de rango bajo; no se publica el rango ni el numero de modulos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; la ventana la define el codificador de texto del checkpoint base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa del adaptador) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | mitnc-1.0 (etiquetada como "other", con LICENSE propio en el repo) |
| Formato de pesos | safetensors (diffusion-single-file); dos ficheros: Krea 2 (234,7 MB) y MOSS Image (148,7 MB) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) aplicado al mecanismo de atención de un modelo de difusión text-to-image. El repositorio no publica arquitectura propia: el autor indica los checkpoints sobre los que se validaron los ejemplos, `darkbeast5C_K2T_bf16` para la variante Krea 2 y `pornmasterMoss_v1` para la variante MOSS Image. El tamaño de fichero (234,7 MB y 148,7 MB) sugiere un adaptador de rango medio, coherente con LoRA de escenario y no con un fine-tuning completo.

No se detallan el número de pasos de entrenamiento, el conjunto de datos, la resolución de entrenamiento ni si hubo procesos de refinamiento como DPO o RLHF (no aplicables habitualmente a difusión). La información disponible se limita a los ajustes de inferencia de los ejemplos publicados: para Krea 2, 8 pasos, CFG 1, sampler Euler con schedule simple y fuerza LoRA 1; para MOSS Image, 50 pasos, CFG 3, sampler Euler con schedule `sgm_uniform` y fuerza LoRA 0,6. El símbolo "+" en la tabla del autor indica ejemplos que combinan otros LoRA además de este.

## Capacidades

- Generación de imágenes fotorrealistas de un garaje de parque de bomberos: camiones rojos en bahías con líneas amarillas, parrillas y parachoques cromados, barras de luces en el techo, mangueras plegadas, compartimentos laterales abiertos y paneles de aluminio antideslizante.
- Dos encuadres de cámara: vista CCTV elevada desde la esquina del techo, con superposiciones de texto tipo "CAM 02 BAY 1" y hora, y plano a nivel de ojos desde la explanada o junto a los camiones.
- Control de elementos de atrezo: estanterías rojas con abrigos de protección beige, cascos amarillos, tuberías aéreas y mangueras de escape amarillas colgantes.
- Composición con personas: el autor recomienda mantener figuras grandes en el encuadre; rostros pequeños y lejanos fallan, por lo que en CCTV conviene situarlas en la mitad cercana de la bahía y en planos amplios ocupar aproximadamente un tercio del encuadre.
- Escenas de uso documentadas: salida nocturna con barra de luces sobre hormigón mojado, sesión fotográfica con tirantes, día de lavado con camisetas blancas empapadas y bombero de turno de noche dormido en el banco.
- Indicaciones de prompt en inglés y chino.
- Integración con ComfyUI mediante LoRA de archivo único.
- No ofrece tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de difusión, no un LLM.

## Casos de uso

- Preproducción de storyboards para cine o video: el LoRA mantiene un único escenario (garaje de bomberos) consistente entre planos, de modo que el equipo de dirección puede generar vistas CCTV y de nivel de ojos del mismo espacio sin deriva visual.
- Ilustración editorial y prensa: generación de imágenes de apoyo para reportajes sobre servicios de emergencias, con control de la colocación de camiones, equipos y señalización en el suelo.
- Diseño de escenarios para videojuegos: conceptualización rápida de un garaje como nivel jugable, con dos cámaras de referencia que se traducen directamente a vistas de motor o a planos de vigilancia.
- Creación de contenido para redes sociales con estética de cámara de seguridad: la vista elevada con superposiciones de texto y hora permite generar piezas con aspecto de grabación genuina, útil para piezas de terror, found footage o simulaciones.
- Calendarios y campañas de temática bomberil: el autor documenta escenas de sesión fotográfica en tirantes y de día de lavado, por lo que el adaptador sirve para producción de material promocional estilizado.
- Archivo y catálogo visual de espacios de trabajo: junto con los modelos hermanos de obras, almacenes y sitios de construcción del mismo autor, permite construir una biblioteca de escenarios industriales con estilos de prompt comunes.
- Prototipado de prompts para pipelines de difusión en ComfyUI: gracias a los ajustes de muestreo documentados por versión, sirve como caso base para calibrar pasos, CFG y sampler en un flujo de trabajo con múltiples LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No existen métricas objetivas (FID, CLIP score, preferencias humanas) en la información del repositorio, y los benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) no son aplicables a un LoRA de difusión.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita. El adaptador pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); el requisito real lo determina el checkpoint base, cuyos parámetros no se documentan en esta ficha.
- GPU recomendadas: no disponible en la información proporcionada. Al tratarse de difusión text-to-image en safetensors, el autor no indica GPU objetivo.
- GPU de consumo: no confirmado. Los ejemplos se generaron con checkpoints en bf16, lo que habitualmente exige memoria superior a la de una GPU de gama media, pero el repositorio no ofrece cifras.
- Despliegue: ComfyUI (etiqueta explícita del repo) y cualquier runtime que cargue LoRA en formato safetensors single-file. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible. Los ejemplos publicados usan 8 pasos con CFG 1 en Krea 2 (configuración rápida) y 50 pasos con CFG 3 en MOSS Image (configuración más lenta), lo que sugiere una diferencia de coste computacional considerable entre ambas variantes.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Fire-Station-Garage | LoRA de escenario para difusion | Krea 2: 234,7 MB; MOSS Image: 148,7 MB | no aplica | sin benchmarks publicados | mitnc-1.0 | Hugging Face y Civitai, 19 descargas |
| Naidan-Construction Site (mismo autor) | LoRA de escenario para difusion | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face |
| Naidan-Parcel Sorting Warehouse (mismo autor) | LoRA de escenario para difusion | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face |

Las alternativas más cercanas son los otros LoRA de la serie "Scenes" y "Workplaces" del propio autor, que comparten metodología de prompting y estilo de documentación. No se dispone de datos para comparar con LoRA de escenario de otros autores.

## Limitaciones y advertencias

- Alcance muy restringido: es un LoRA de escenario único y no un modelo generalista; fuera del dominio del garaje de bomberos su comportamiento no está documentado.
- Degradación con figuras pequeñas: el autor advierte explícitamente que los rostros lejanos y diminutos fallan, lo que limita los planos generales con personas al fondo.
- Dependencia del checkpoint base: los resultados están validados con `darkbeast5C_K2T_bf16` y `pornmasterMoss_v1`; con otros checkpoints el comportamiento puede variar de forma significativa.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar detalles incoherentes en la señalización, los textos de las superposiciones de CCTV o la estructura de los vehículos; el texto debe especificarse entre comillas en el prompt.
- Licencia: se declara `mitnc-1.0` con etiqueta "other" y remite a un LICENSE propio. No se detallan en la información disponible las condiciones de uso comercial, por lo que conviene revisar el fichero antes de cualquier explotación productiva.
- Idiomas limitados a chino e inglés; el prompt en castellano no está documentado.
- Advertencia de contenido: los ejemplos y el material del autor incluyen escenarios de sesión fotográfica con desnudez parcial y el checkpoint base mencionado para una variante, `pornmasterMoss_v1`, indica un ecosistema orientado a contenido para adultos; debe tenerse en cuenta en despliegues corporativos o de cara al público.
- Cifras de adopción muy bajas (19 descargas, 1 like) y repositorio creado el 29 de diciembre de 2026: no hay evidencia comunitaria de estabilidad ni de soporte.
- No se publican datos de sesgo, seguridad ni filtrado de contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Fire-Station-Garage
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Fire-Station-Garage/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Fire-Station-Garage/blob/main/SHA256SUMS.txt
- Peso Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Fire-Station-Garage/resolve/main/firestationgarageconcept_krea2--v3463536.safetensors
- Peso MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Fire-Station-Garage/resolve/main/firestationgarageconcept--v3436381.safetensors
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3025776
- Serie Scenes: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie Workplaces: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-workplaces
- Versión Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3463536
- Versión MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3436381
- Civitai (modelo): https://civitai.com/models/3025776
- Civitai (versión Krea 2): https://civitai.com/models/3025776?modelVersionId=3463536
- Civitai (versión MOSS Image): https://civitai.com/models/3025776?modelVersionId=3436381
- Ejemplos: https://civitai.com/images/148635009, https://civitai.com/images/148635010, https://civitai.com/images/148635063, https://civitai.com/images/147172378, https://civitai.com/images/147172384
- Modelo hermano Construction Site: https://huggingface.co/Rupert-Griffin12/Naidan-Construction-Site
