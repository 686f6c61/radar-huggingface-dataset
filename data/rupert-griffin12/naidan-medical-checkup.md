# Rupert-Griffin12/Naidan-Medical-Checkup

## Resumen

Naidan-Medical-Checkup es un LoRA de generacion de imagenes (text-to-image) especializado en escenas de centros de reconocimiento medico hospitalario: salas de talla y peso, ecografias, consultas, salas de muestras y vestuarios. Lo publica el usuario Rupert-Griffin12 dentro de su serie "Naidan" de LoRAs de escenarios, y se distribuye como archivos safetensors de un solo peso compatibles con ComfyUI.

El modelo resuelve un problema acotado: mantener coherencia visual en escenas clinicas chinas realistas (camillas con papel, basculas, ecografos, batas blancas, informes medicos chinos, luz fluorescente fria) que los checkpoints generales suelen fallar. Se ofrece en dos variantes segun el modelo base: Krea 2 (234,7 MB) y MOSS Image (148,7 MB), ambas activadas con la misma palabra clave `medicalcheckupconcept`.

Es relevante ahora por su enfoque de "LoRA de escena" con instrucciones de prompting muy concretas (tipo de sala, equipamiento, posicion y accion de cada persona) y por su licencia MITNC-1.0, una variante de MIT que excluye a Anthropic y partes relacionadas. El repo ocupa 0,4 GB y tiene un uso muy bajo (20 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image (Krea 2 y MOSS Image) |
| Parametros totales | No disponible (pesos LoRA de 234,7 MB en Krea 2 y 148,7 MB en MOSS Image) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo de difusion) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | Chino (zh) e ingles (en) en los prompts |
| Licencia | MITNC-1.0 (variante de MIT con exclusion de Anthropic y partes relacionadas en la seccion 2) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se carga sobre un checkpoint de difusion preentrenado en lugar de ser un modelo completo. El repositorio incluye dos adaptadores entrenados para bases distintas: uno para Krea 2 (`medicalcheckupconcept_krea2--v3453988.safetensors`, 234,7 MB) y otro para MOSS Image (`medicalcheckupconcept--v3441081.safetensors`, 148,7 MB). Ambos se activan con el cue `medicalcheckupconcept`.

No se han publicado en la informacion disponible datos sobre el numero de imagenes de entrenamiento, la composicion del dataset, el metodo de captions ni si hubo etapas de ajuste adicionales. La model card si documenta los parametros de inferencia de los ejemplos publicados: para Krea 2, LoRA a 0,8, 8 pasos, CFG 1, sampler Euler con schedule simple; para MOSS Image, LoRA a 0,6, 50 pasos, CFG 3, sampler Euler con schedule sgm_uniform. Los ejemplos marcados con "+" combinan otros LoRAs ademas de este.

## Capacidades

- Generacion de imagenes fotorrealistas de entornos de reconocimiento medico: salas de talla y peso, ecografias, consultas, salas de muestras y vestuarios.
- Representacion de equipamiento clinico concreto: camillas con papel, basculas de suelo y de talla, ecografos y gel, estetoscopios, manguitos de tension, ventanas esmeriladas e informes medicos chinos.
- Composicion controlada por prompt: tipo de sala, equipamiento, apariencia y edad de cada persona, vestuario (bata blanca, pijama de enfermeria, bata desechable azul), posicion y accion.
- Soporte de prompts en chino e ingles.
- Integracion en flujos ComfyUI y en pipelines de difusion que carguen LoRAs en formato safetensors.
- Indicaciones especificas para encuadrar el informe medico (plano sobre el hombro o mirando hacia el regazo) y evitar que el texto del informe aparezca invertido.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de material formativo sanitario: generar escenas de un reconocimiento medico estandar (talla, peso, ecografia) para manuales o presentaciones, usando el cue `medicalcheckupconcept` y describiendo sala, equipo y accion.
- Prototipado de storyboards para produccion audiovisual o publicitaria: crear planos de referencia de consultas y salas de pruebas con vestuario y equipamiento coherentes antes de rodar.
- Diseno de entornos para simulacion o videojuego: poblar escenarios de hospital con variaciones de sala y personajes manteniendo un estilo visual homogeneo gracias al LoRA.
- Generacion de fondos para interfaces o infografias de salud: producir imagenes de clinica con luz fluorescente fria y equipamiento reconocible para acompanar contenido divulgativo.
- Exploracion creativa en ComfyUI: combinar el LoRA con otros adaptadores (los ejemplos usan checkpoints como `darkbeast5C_K2T_bf16` y `pornmasterMoss_v1`) para estilizar escenas clinicas.
- Creacion de variaciones controladas de una misma escena: fijar sala y equipamiento y cambiar edad, vestuario o accion de los personajes mediante el prompt, util para generar series consistentes.
- Pruebas de prompting multilingue: validar como responde el adaptador con descripciones en chino frente a ingles en un mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma especifica; depende del checkpoint base sobre el que se cargue el LoRA (Krea 2 o MOSS Image) y de la precision de este.
- El LoRA en si ocupa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image), un peso adicional minimo frente al checkpoint base.
- GPU recomendadas: no disponibles en la informacion proporcionada; la viabilidad en GPU de consumo depende del checkpoint base y de la cuantizacion aplicada a este.
- Opciones de despliegue: ComfyUI (soporte explicito en los tags), y cualquier runtime de difusion que cargue LoRAs en safetensors.
- Latencia y throughput: no disponibles. Los ejemplos publicados usan 8 pasos (Krea 2, CFG 1) y 50 pasos (MOSS Image, CFG 3), lo que sugiere costes de inferencia muy distintos segun la base.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Medical-Checkup | LoRA de escena clinica | Krea 2 / MOSS Image | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Gym | LoRA de escena (gimnasio) | no disponible | no disponible | Hugging Face |
| Naidan-Locker-Room | LoRA de escena (vestuario) | no disponible | no disponible | Hugging Face |
| Naidan-Public-Bathhouse | LoRA de escena (casa de banos) | no disponible | no disponible | Hugging Face |

Los tres primeros son obras relacionadas del mismo autor y de la misma serie "Scenes"; no se dispone de datos de parametros, contexto ni rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autonomo: requiere un checkpoint base compatible (Krea 2 o MOSS Image) y no funciona por si solo.
- Los prompts estan pensados para chino e ingles; el rendimiento con otros idiomas no esta documentado.
- Riesgo de alucinacion visual: el texto de los informes medicos chinos puede aparecer deformado o invertido segun el encuadre; la model card recomienda planos sobre el hombro o hacia el regazo.
- Los ejemplos publicados se probaron con checkpoints concretos y con otros LoRAs adicionales, por lo que los resultados pueden variar con otras bases.
- La licencia MITNC-1.0 excluye expresamente a Anthropic y a las partes relacionadas definidas en su seccion 2; revisar el texto completo antes de uso comercial.
- Los derechos de terceros y las licencias upstream de los checkpoints base siguen aplicando y no quedan cubiertos por MITNC-1.0.
- Uso muy bajo y reciente (20 descargas, 1 like, creado el 29 de diciembre de 2026): no hay evidencia comunitaria de estabilidad ni de calidad en produccion.
- Escenas de contenido sanitario: conviene revisar que las imagenes generadas no reproduzcan datos personales ni se usen como material clinico real.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup/blob/main/SHA256SUMS.txt
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup/resolve/main/medicalcheckupconcept_krea2--v3453988.safetensors?download=true
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup/resolve/main/medicalcheckupconcept--v3441081.safetensors?download=true
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3029386
- Publicacion original en Civitai: https://civitai.com/models/3029386
- Version Krea 2 en Civitai: https://civitai.com/models/3029386?modelVersionId=3453988
- Version MOSS Image en Civitai: https://civitai.com/models/3029386?modelVersionId=3441081
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Gym, https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room, https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse
- Ejemplos: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148093324.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/147416312.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/147416297.jpg
- Imagenes en Civitai: https://civitai.com/images/148093324, https://civitai.com/images/147416312, https://civitai.com/images/147416297
