# VolumaBio/mouse-knee-growth-plate

## Resumen

VolumaBio/mouse-knee-growth-plate es un conjunto de checkpoints fine-tuneados de SAM 3.1 de Meta (facebook/sam3.1) para segmentación semántica de la placa de crecimiento (growth plate) en secciones coronales de micro-CT de rodillas de ratón. Lo desarrolla VolumaBio y se publica como adaptadores parciales: cada fichero contiene únicamente los tensores entrenados (LoRA de rango 16 en los 32 bloques de atención ViT, convoluciones de cuello, encoder de fusión, decodificador de píxel, cabeza de segmentación semántica y un refiner de alta resolución de 504×504 inicializado a cero), con 22,56 M de parámetros entrenables, y debe cargarse sobre los pesos base de SAM 3.1 obtenidos de Meta bajo la SAM License.

El modelo resuelve un problema concreto de imagen biomédica: localizar automáticamente la placa de crecimiento tibial en escaneos micro-CT de rodilla de ratón y derivar una línea de corte (cut line) entre las caras proximal y distal, que sirve como punto de partida revisable por un humano o un agente de verificación en flujos de trabajo de osteoartritis. Se publican tres checkpoints (band-s0.pt, band-s1.pt, band-s2.pt) entrenados con tres semillas distintas, que se combinan mediante votación con abstención.

Es relevante porque muestra un caso real de fine-tuning paramétrico eficiente (LoRA + refiner) sobre un modelo de segmentación de propósito general, con métricas de error en micrómetros (mediana de 13,7 µm en un escaneo de test y 15,5 µm en validación) y una receta de inferencia reproducible, aunque el código de inferencia reside en un repositorio privado de Voluma y los escaneos no son públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3.1 (ViT con 32 bloques de atención) + LoRA rango 16 + neck convolucional + fusion encoder + pixel decoder + semantic_seg_head + HighResSkipRefiner 504×504 (arch: sam3_semantic_v1) |
| Parametros totales | 22,56 M entrenables (adaptadores); pesos base SAM 3.1 aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; prompt textual en inglés: "growth plate") |
| Licencia | sam-license (other, con license_link: LICENSE) |
| Formato de pesos | PyTorch (.pt); repo de 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte de SAM 3.1 de Meta y añade adaptadores LoRA de rango 16 en los 32 bloques de atención del ViT, junto con convoluciones de cuello, encoder de fusión, decodificador de píxel, cabeza de segmentación semántica y un HighResSkipRefiner de 504×504 inicializado a cero. No incluye decodificador DETR ni presence head. El checkpoint se carga sobre sam3.1_multiplex.pt mediante Sam3SemanticPlate.from_checkpoint(...).

El entrenamiento se realizó sobre secciones coronales de 25 escaneos micro-CT de rodillas de ratón (vóxeles de 10,5 µm) del conjunto de osteoartritis del laboratorio Yao, excluyendo seis rodillas reservadas para el benchmark frontier. El conjunto de entrenamiento tiene 376 secciones (353 positivas de banda de placa de crecimiento y 23 negativas etiquetadas como no_visible_plate), etiquetadas con trazas de caras proximal/distal de Astra v2.5. Se validó en 58 secciones calificadas por expertos de 4 escaneos adicionales y se probó en 29 secciones de 2 escaneos reservados. Cada semilla se entrenó 1000 pasos con batch size 2, schedule coseno, pérdida boundary_dou más una pérdida auxiliar 288×288 con peso 0,3, y aumento de rotación de ±15°. La receta de inferencia publicada predice cada semilla a umbral 0,5, enmascara la banda al contorno de la tibia, extrae la línea de corte de la línea media entre las dos caras de la banda y vota las tres regiones con abstención.

## Capacidades

- Segmentación semántica de la placa de crecimiento en secciones coronales de micro-CT de rodilla de ratón.
- Generación de una línea de corte (cut line) a partir de la banda segmentada, mediante post-procesado (band_to_region.py).
- Segmentación guiada por prompt textual en inglés ("growth plate").
- Combinación de tres semillas mediante votación con abstención (vote.py --abstain) o promedio de probabilidades.
- Uso como paso previo a revisión humana o de agente en flujos de medición de osteoartritis.
- No dispone de capacidades de texto, código, razonamiento general, tool calling, agentes multi-paso ni multilingüismo; es un modelo de imagen especializado.

## Casos de uso

- Medición de la placa de crecimiento en estudios de osteoartritis: el modelo segmenta la banda y deriva la línea de corte, que un investigador revisa para obtener medidas reproducibles en series de micro-CT de ratón.
- Pre-etiquetado en pipelines de anotación: genera la línea de corte inicial que un experto valida, reduciendo el tiempo de etiquetado manual en secciones coronales.
- Control de calidad automatizado en escaneos nuevos: la votación con abstención entre tres semillas marca secciones dudosas (por ejemplo, cuando una semilla no devuelve predicción) para revisión prioritaria.
- Análisis longitudinal de cohortes: al ser determinista por semilla y con umbral configurable, permite procesar lotes de secciones con un protocolo fijo y comparar medidas entre grupos experimentales.
- Integración en flujos de trabajo de laboratorio con GPU: la receta de inferencia (predict_semantic.py, band_to_region.py, vote.py) se ejecuta en el contenedor de jobs GPU de Voluma sobre escaneos preprocesados con la tibia aislada y rejilla remuestreada.
- Investigación metodológica en segmentación médica: sirve como ejemplo reproducible de fine-tuning LoRA + refiner de alta resolución sobre SAM 3.1 con métricas en micrómetros y análisis de semillas.
- Detección de secciones sin placa visible: las 23 secciones negativas de entrenamiento permiten al modelo abstenerse en cortes donde la placa no aparece, evitando líneas de corte espurias.

## Benchmarks y rendimiento

Métrica: distancia de la línea de corte, mediana por sección en µm (mediana de la distancia entre la línea de corte de la etiqueta y la implícita en la predicción, promediada sobre secciones). Una sección sin predicción puntúa 1050 µm.

| Modelo / configuración | OA8-19L (test, 6 líneas expertas) | OA6-9RK (test, 15 líneas v2-region) | 4 escaneos de validación (58 líneas expertas) |
|---|---|---|---|
| DETR band legacy (v2 + all midpoints), voto de 3 semillas | — | 18,1 | 21,8 (Val58) / 29,8 (v2-region) |
| Semántico + refiner 504×504 + negativas, regiones por semilla votadas con abstención (receta publicada) | — | — | 15,5 (p95 63,9; 0/58 vacías) |
| Semántico + refiner 504×504 + negativas, probabilidades promediadas | 13,7 (p95 61,2; 0 % FP lejanos) | 21,0 (mediana de medianas) | 15,4 (p95 74,2; 0,23 % FP lejanos; 0/58 vacías) |

Los escaneos de test solo se puntuaron con el ensemble promediado. Ambas filas de Val58 incluyen el enmascarado al contorno óseo y los arreglos de sellado de extremos corticales de band_to_region.py; las puntuaciones de test (13,7 µm en OA8-19L y 21,0 µm en OA6-9RK) se registraron antes de esos arreglos de post-procesado. En las 9 semillas semánticas verificadas, 0/522 secciones de validación quedaron vacías.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 1,3 GB y los adaptadores son 22,56 M de parámetros, pero hay que cargar los pesos base de SAM 3.1 (sam3.1_multiplex.pt), cuyo tamaño no se indica en la información disponible.
- GPU recomendadas: no disponible; el autor menciona ejecución en el contenedor de jobs GPU de Voluma sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: inferencia mediante el código de training/plate-finetune/ (predict_semantic.py, band_to_region.py, vote.py) con uv sync; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VolumaBio/mouse-knee-growth-plate | 22,56 M entrenables sobre SAM 3.1 | Imagen (secciones coronales micro-CT) | 13,7 µm (OA8-19L), 21,0 µm (OA6-9RK), 15,5 µm (Val58) | sam-license | Pesos públicos; código de inferencia en repo privado |
| DETR band legacy (v2 + all midpoints), 3 semillas | no disponible | Imagen | 18,1 µm (OA6-9RK), 21,8 µm (Val58) | no disponible | Uso interno de Voluma |
| SAM 3.1 base (facebook/sam3.1) | no disponible | Imagen con prompt | No especializado en placa de crecimiento; sin métricas en este dominio | SAM License | Público en Hugging Face |

No se dispone de otros modelos comparables especializados en placa de crecimiento de rodilla de ratón en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con escaneos y escáner de un solo laboratorio; sin probar en otros protocolos, edades o resoluciones.
- Con el umbral por defecto 0,5, una semilla de banda no devuelve nada en aproximadamente una de cada veinte secciones; una sección vacía no tiene línea de corte. A umbral 0,3 ninguna de las 261 predicciones en los seis escaneos puntuados quedó vacía, pero un escaneo nuevo podría tener alguna; la votación con abstención descarta esa semilla.
- El conjunto de test (2 escaneos) y validación (4 escaneos) es pequeño; en un escaneo de validación (OA8-21L) el voto de banda es ligeramente peor que el de región (39,4 frente a 38 µm).
- En secciones extremas donde la placa cubre solo parte de la sección, el modelo de banda puede dibujar una línea de ancho completo a través de otro hueso, y puede marcar un hueso redondo separado que la extracción de línea une a la banda.
- No apto para uso clínico ni para hueso humano u de otras especies.
- Uso previsto: medición de investigación con la tibia aislada, rejilla remuestreada, secciones coronales y ventana HU [-1000, 7000]; la línea de corte es un punto de partida sujeto a revisión humana o de agente.
- Los escaneos no son públicos y el código de inferencia está en un repositorio privado de Voluma, lo que limita la reproducibilidad externa.
- Restricciones de licencia: sam-license (other); es necesario obtener los pesos base de SAM 3.1 de Meta bajo la SAM License y cumplir sus términos para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VolumaBio/mouse-knee-growth-plate
- Modelo base: https://huggingface.co/facebook/sam3.1
- Repositorio de código y receta: https://github.com/voluma-bio/voluma-2/tree/main/training/plate-finetune
