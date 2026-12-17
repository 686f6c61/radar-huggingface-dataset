# xdiag-ai/porteiro-v2

## Resumen

Porteiro v2 es un adaptador LoRA de clasificación de planos ecográficos fetales construido sobre el modelo multimodal Qwen/Qwen3.5-0.8B y publicado por xdiag-ai. Su tarea es recibir una captura de pantalla de una ecografía obstétrica (con el texto en pantalla cubierto) y devolver una única etiqueta entre nueve clases: cráneo, abdomen, fémur, arteria umbilical, arteria cerebral media (ACM), arteria uterina, conducto venoso, líquido amniótico y frecuencia cardíaca fetal (FC). El nombre "porteiro" (portero) alude a su función de enrutamiento: derivar únicamente las pantallas de biometría hacia el modelo de medida posterior.

El modelo se entrenó con 17.893 pantallas de entrenamiento y 2.828 de test procedentes de un archivo clínico de ecografía obstétrica, con las etiquetas extraídas por OCR del texto en pantalla y partición por paciente. Se aplicó un LoRA de rango 32 que incluye la torre de visión, durante una época, con unas 8,5 horas de entrenamiento en una RTX 3080 Ti. El repositorio ocupa 0,1 GB y contiene únicamente el adaptador y la model card.

Es relevante porque ilustra un caso de uso muy específico en IA médica: clasificación de vistas ecográficas con mitigación explícita de atajos (inpainting del texto, cruces y cajas, más marcas señuelo de otras pantallas). La versión publicada es la anterior a la que el equipo usa en producción (v3 con umbral 0,9); la v2 no dispone de clase "otra", por lo que toda pantalla se asigna a una de las nueve clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B, modelo multimodal con torre de visión; rango 32 incluyendo la torre de visión |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base tiene 0,8B según su nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors como adaptador LoRA) |
| Idiomas soportados | Portugués (pt); la model card indica portugués de Brasil para prompts y respuestas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 acoplado a Qwen/Qwen3.5-0.8B, un modelo base multimodal con torre de visión. El adaptador se entrena también sobre la torre de visión, de modo que el modelo procesa la imagen de la pantalla ecográfica y emite una etiqueta de texto correspondiente a una de las nueve clases. El entrenamiento consistió en una época sobre 17.893 pantallas, con 2.828 pantallas reservadas para test, en aproximadamente 8,5 horas sobre una RTX 3080 Ti.

Los datos provienen de un archivo clínico de ecografía obstétrica; la clase se obtuvo por OCR del texto presente en la pantalla y la partición se hizo por paciente para evitar fuga de información. Para prevenir atajos, todo el texto, las cruces de medida y las cajas se rellenaron con píxeles vecinos (inpainting) y se añadieron marcas señuelo extraídas de otras pantallas, de forma que el modelo no pueda inferir la clase a partir de la marca de cobertura; una prueba de intercambio (swap test) verifica esta propiedad. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales de preentrenamiento.

## Capacidades

- Clasificación de una imagen de ecografía fetal en una de nueve clases: cráneo, abdomen, fémur, arteria umbilical, ACM, arteria uterina, conducto venoso, líquido amniótico y frecuencia cardíaca fetal.
- Entrada de imagen con el texto en pantalla cubierto mediante inpainting y marcas señuelo.
- Salida de una sola palabra (la etiqueta de clase) en portugués.
- Enrutamiento de pantallas de biometría hacia un modelo de medida posterior (función de "portero").
- Capacidades de visión heredadas del modelo base Qwen/Qwen3.5-0.8B a través del LoRA sobre la torre de visión.
- No dispone de clase "otra": no puede indicar que una pantalla no pertenece a ninguna de las nueve clases.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas ni generación de código específicas para este adaptador.

## Casos de uso

- Enrutamiento de pantallas en un flujo de biometría fetal: el modelo actúa como primer filtro que asigna cada captura a una de las nueve clases, de modo que solo las pantallas de biometría pasan al modelo de medida. Es adecuado porque su salida es una etiqueta única y determinista entre clases predefinidas.
- Clasificación automática de archivos ecográficos retrospectivos: permite etiquetar grandes volúmenes de capturas de un archivo clínico obstétrico (como las 17.893 pantallas usadas en entrenamiento) para indexarlas por plano anatómico y facilitar búsquedas y auditorías.
- Control de calidad de adquisiciones: al clasificar cada pantalla, se puede comprobar si un protocolo de ecografía fetal incluye los planos esperados (cráneo, abdomen, fémur, etc.) y detectar vistas ausentes en un estudio.
- Selección de capturas para revisión médica: el modelo prioriza qué pantallas requieren revisión por un especialista según su clase, reduciendo el volumen de revisión manual.
- Investigación en clasificación de vistas ecográficas: el adaptador y su metodología anti-atajos (inpainting y marcas señuelo) sirven como referencia reproducible para entrenar clasificadores de planos con LoRA sobre modelos multimodales pequeños.
- Prototipado de asistentes clínicos en portugués: al estar entrenado con prompts y respuestas en portugués de Brasil, puede integrarse en prototipos de software clínico dirigidos a ese idioma.
- Evaluación de modelos con conjuntos públicos: el modelo se ha evaluado frente a FETAL_PLANES_DB (Barcelona), por lo que puede usarse como línea base en experimentos de clasificación de planos fetales.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Test interno (2.828 pantallas) | Exactitud global | 98,0 % |
| FETAL_PLANES_DB (Barcelona), clases conocidas | Exactitud | 99,3 % |
| FETAL_PLANES_DB, clase "otra" (tórax, 1.718 pantallas) | No aplica: no sabe decir "otra"; 1.141 pantallas de tórax se clasificaron como abdomen | — |

La model card indica que la versión en uso actual es la v3 con umbral 0,9, con 98,1 % en el conjunto interno y 98,4 % en "otra"; en FETAL_PLANES_DB con umbral 0,9, 92,2 % en clases conocidas y 83,9 % en "otra". La v2 publicada no dispone de umbral ni de clase "otra". Las confusiones más frecuentes de la v2 son fémur frente a abdomen y FC frente a arteria umbilical.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,1 GB y el modelo base tiene 0,8B de parámetros, por lo que la inferencia cabe con holgura en GPU de consumo.
- GPU recomendadas: el entrenamiento se realizó en una RTX 3080 Ti (8,5 horas, una época); no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con suficiente VRAM para el modelo base de 0,8B y su torre de visión; no se especifica la VRAM mínima.
- Opciones de despliegue: el repositorio usa la librería PEFT; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (clasificadores de planos ecográficos fetales con adaptadores LoRA sobre modelos multimodales pequeños). Como referencia del propio proyecto, la model card menciona las versiones v1 (descartada), v3 (en uso) y v4/v4c (descartada/registro), pero no ofrece comparativas con modelos externos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Porteiro v2 | Adaptador LoRA sobre Qwen3.5-0.8B | No disponible | 98,0 % test interno; 99,3 % FETAL_PLANES_DB (clases conocidas) | Apache 2.0 | Hugging Face (xdiag-ai/porteiro-v2) |
| Modelos comparables externos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No puede decir "ninguna de las nueve": de 1.718 pantallas de tórax en FETAL_PLANES_DB, 1.141 se clasificaron como abdomen. Este comportamiento limita su uso fuera de las clases previstas.
- Confusiones conocidas: fémur frente a abdomen y frecuencia cardíaca fetal frente a arteria umbilical.
- Modelo de investigación: la model card indica explícitamente que no sustituye el examen ni el informe del médico.
- Sesgos: los datos provienen de un archivo clínico obstétrico concreto, con etiquetas derivadas por OCR del texto en pantalla; no se documentan análisis de sesgo por subpoblaciones, equipos o centros.
- Riesgo de alucinación: al emitir siempre una de las nueve etiquetas, puede asignar una clase a pantallas que no corresponden a ninguna, como muestra el caso del tórax.
- Limitaciones de idioma: entrenado en portugués (Brasil); no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial; el modelo base Qwen/Qwen3.5-0.8B también es Apache 2.0 según la model card.
- Caveats para producción: la versión publicada es la anterior a la usada en producción (v3 con umbral 0,9); la v2 carece de umbral de rechazo y de clase "otra". Solo se publican el adaptador y la model card; no se publican pantallas, informes ni datos de pacientes.

## Enlaces

- Hugging Face: https://huggingface.co/xdiag-ai/porteiro-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conjunto de evaluación mencionado: FETAL_PLANES_DB (Barcelona); no se proporciona enlace en la información disponible.
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
