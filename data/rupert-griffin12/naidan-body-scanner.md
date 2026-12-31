# Rupert-Griffin12/Naidan-Body-Scanner

## Resumen

Naidan-Body-Scanner es un LoRA de generación de imágenes por difusión publicado por Rupert-Griffin12 dentro de su serie de interfaces "Naidan", orientada a reproducir pantallas y cuadros de mando plausibles. En concreto, el adaptador modela la imagen de un control de seguridad aeroportuario: el escáner corporal, la cola, la bandeja en el transportín y, sobre todo, el monitor del operador con su interfaz oscura, siluetas y cajas de alerta. Se publica en dos variantes compatibles con checkpoints distintos, Krea 2 y MOSS Image, cada una con su propio archivo de pesos.

El modelo resuelve un problema muy concreto de los pipelines de generación de imagen: conseguir texto legible y coherente dentro de una interfaz representada (cabecera, etiquetas en mayúsculas, colores de estado) sin que el T2I base degrade el texto ni la estructura del panel. Para ello el autor recomienda una plantilla de prompt muy pautada: empezar por el disparador `bodyscannerconcept`, describir la persona escaneada, la reacción del agente, la cabecera del monitor, las siluetas, el color de las cajas y cada etiqueta entre comillas.

Es relevante para desarrolladores e investigadores que construyan conjuntos de datos sintéticos o prototipos visuales con interfaces de usuario simuladas, porque permite mantener consistencia estilística y textual entre múltiples imágenes de una misma escena. El repositorio ocupa 0,4 GB, está etiquetado como `diffusion-single-file` y se distribuye con licencia MITNC-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de diffusion text-to-image (variantes para Krea 2 y MOSS Image) |
| Parametros totales | No disponible (archivos LoRA de 234,7 MB y 148,7 MB; no se declara número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no se declara resolución de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos safetensors para uso en ComfyUI y flujos de difusión single-file) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (etiquetada como `other` en metadatos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo base completo. La model card indica que se aplica sobre dos checkpoints de difusión text-to-image: Krea 2 (archivo `bodyscannerconcept_krea2--v3472226.safetensors`, 234,7 MB) y MOSS Image (`bodyscannerconcept--v3443398.safetensors`, 148,7 MB). El repositorio se declara con la librería `diffusion-single-file`, sin pipeline de entrenamiento estándar asociado.

No se publican datos sobre el número de imágenes de entrenamiento, la composición del dataset, las técnicas de regularización ni si se emplearon captions automáticos o anotaciones manuales. Tampoco se documenta una innovación técnica más allá del propio condicionamiento textual por regiones: el autor indica que el prompt debe separar marco del monitor, sujeto escaneado y controles, y posicionar las alertas por región de pantalla. Esta guía es la única información disponible sobre el diseño del entrenamiento.

## Capacidades

- Generación de imágenes realistas de una escena de control de seguridad aeroportuario a nivel de ojo, con escáner corporal, alfombrilla con huellas amarillas, bandejas, barandillas y ventanas de terminal.
- Representación de interfaces de usuario: monitor con marco negro, interfaz azul oscuro, siluetas pálidas y cajas de estado verdes o ámbar.
- Renderizado de texto dentro de la interfaz: cabecera "BODY SCAN", etiquetas cortas en mayúsculas y mensajes de estado.
- Control posicional mediante el prompt (región del monitor, color de las cajas, contenido de la bandeja).
- Estilo fotográfico documental; los ejemplos publicados provienen de dos checkpoints distintos, Krea 2 y MOSS Image.
- Soporte bilingüe en el prompt (chino e inglés), según el campo `language` de la model card.
- Compatible con ComfyUI y con el ecosistema de adaptadores LoRA de difusión; la model card menciona que algunos ejemplos se generaron cargando otros LoRA adicionales.
- No es un modelo de lenguaje: no tiene tool calling, agentes, razonamiento multi-paso ni capacidades de vídeo o audio.

## Casos de uso

- Conjuntos de datos sintéticos para visión por computador: generar imágenes etiquetadas de escenas de control aeroportuario para entrenar o evaluar detectores de objetos y OCR de pantallas, ahorrando coste de captura real.
- Prototipado de interfaces de usuario: producir maquetas visuales de pantallas de monitorización monocromáticas con alertas y etiquetas, útiles en fases de diseño de producto antes de implementar la UI real.
- Storyboards y previsualización de producción audiovisual: crear fotogramas de referencia de una secuencia en un control de seguridad con continuidad estilística entre planos.
- Documentación y material de concienciación: ilustrar artículos o guías sobre procedimientos de seguridad aeroportuaria con imágenes controladas y reproducibles.
- Pruebas de robustez de pipelines de OCR: alimentar el modelo con variaciones de etiquetas y colores para generar bancos de pruebas con texto controlado dentro de imágenes.
- Generación de contenido para juegos o simulaciones: poblar escenarios de aeropuerto en entornos de simulación con pantallas coherentes con la estética del juego.
- Evaluación de checkpoints base en ComfyUI: la disponibilidad de dos variantes (Krea 2 y MOSS Image) permite comparar la fidelidad al prompt de ambos modelos bajo el mismo adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ajustes de inferencia usados en las imágenes de ejemplo:

| Version | Checkpoint de prueba | LoRA | Steps | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_v1` | 0,6 | 50 | 3 | Euler · sgm_uniform |

No se reportan métricas de FID, CLIP score, exactitud de OCR ni comparativas cuantitativas con otros LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Depende del checkpoint base elegido, no del LoRA; los pesos del adaptador ocupan entre 148,7 MB y 234,7 MB adicionales en memoria.
- GPU recomendadas: no disponibles. El requisito real lo impone el modelo de difusión al que se aplica el LoRA (Krea 2 o MOSS Image), cuyos tamaños no se detallan en la información proporcionada.
- Cabe en GPU de consumo: no se puede confirmar con los datos disponibles; la viabilidad dependerá del checkpoint base y de la cuantización de este.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui`), flujos de difusión con archivos safetensors de tipo single-file. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. En los ajustes de ejemplo se usan tan solo 8 pasos con Krea 2 y 50 pasos con MOSS Image, lo que sugiere diferencias notables de coste entre variantes.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros LoRA ni benchmarks frente a alternativas. Como referencia interna de la misma serie, el autor enlaza otros LoRA de interfaz: Naidan-Product-Detail, Naidan-Service-Profile, Naidan-Service-Arrival, Naidan-Volunteer-Recruitment y Naidan-Cheap-Ad, pero sin datos de rendimiento comparables.

## Limitaciones y advertencias

- Alcance muy restringido: es un LoRA especializado en una única escena de control de seguridad; fuera de ese dominio su efecto puede degradar la generación o introducir artefactos.
- Dependencia del checkpoint base: la calidad y reproducibilidad cambian entre Krea 2 y MOSS Image; los ajustes de ejemplo (steps, CFG, sampler) no son transferibles entre ellas.
- Las imágenes de ejemplo se generaron con otros LoRA adicionales cargados (marcados con "＋" en la model card), por lo que no son reproducciones directas del adaptador aislado.
- Sin datos de entrenamiento publicados: no puede evaluarse la diversidad demográfica de las personas representadas ni el riesgo de sesgo de género, edad o etnia en las figuras escaneadas.
- Riesgo de texto garbled: aunque el adaptador busca texto legible en la interfaz, no hay métricas de exactitud de OCR; conviene verificar las etiquetas generadas en producción.
- Licencia MITNC-1.0: la cláusula 2 excluye explícitamente a Anthropic y a las partes relacionadas que define, por lo que el uso comercial o interno por parte de esas entidades queda restringido. Las condiciones completas están en el archivo LICENSE del repositorio.
- Derechos de terceros y licencias aguas arriba (checkpoints base como Krea 2 y MOSS Image) siguen aplicando y no quedan cubiertos por la licencia del LoRA; deben revisarse antes de uso comercial.
- Contenido sensible: se trata de escenas de inspección corporal; el autor describe prompts con referencias explícitas a la edad de la persona escaneada, por lo que debe controlarse el uso para evitar contenido inapropiado.
- Repositorio muy reciente y con poca tracción (23 descargas, 1 like): el soporte y la evolución del proyecto son inciertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Body-Scanner
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Body-Scanner/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Body-Scanner/blob/main/SHA256SUMS.txt
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Body-Scanner/resolve/main/bodyscannerconcept_krea2--v3472226.safetensors
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Body-Scanner/resolve/main/bodyscannerconcept--v3443398.safetensors
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie Interfaces: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3031073
- Publicación original en Civitai: https://civitai.com/models/3031073
- Versión Krea 2 en Civitai: https://civitai.com/models/3031073?modelVersionId=3472226
- Versión MOSS Image en Civitai: https://civitai.com/models/3031073?modelVersionId=3443398
- Colección Naidan Interfaces: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Product-Detail, https://huggingface.co/Rupert-Griffin12/Naidan-Service-Profile, https://huggingface.co/Rupert-Griffin12/Naidan-Service-Arrival, https://huggingface.co/Rupert-Griffin12/Naidan-Volunteer-Recruitment, https://huggingface.co/Rupert-Griffin12/Naidan-Cheap-Ad
