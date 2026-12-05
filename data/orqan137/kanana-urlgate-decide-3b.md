# orqan137/Kanana-URLGate-Decide-3B

## Resumen

Kanana-URLGate-Decide-3B es un adaptador de decisión construido sobre el modelo base congelado `kakaocorp/kanana-2-v-decide-3b-2611`, desarrollado por el usuario orqan137. Su función es devolver una distribución de probabilidad de phishing a partir de una URL y, opcionalmente, texto de página offline. El modelo no abre la URL ni ejecuta HTML, JavaScript u otro contenido, lo que lo convierte en una pieza de una arquitectura de seguridad en la que un colector aislado extrae el texto antes de invocar al modelo.

El adaptador no redistribuye los pesos del modelo base: entrena únicamente un adaptador residual compartido de rango 64 (327.680 parámetros matriciales más términos de escala y sesgo) sobre los embeddings de decisión congelados de 2.560 dimensiones. El paquete se publica bajo la licencia kanana-open-license y soporta tareas de detección de phishing y clasificación de temáticas de noticias coreanas (KLUE YNAT).

Es relevante porque aborda un problema de ranking de eventos raros (phishing) con métricas adecuadas (Average Precision y precisión a recall del 90%), y porque su enfoque de adaptador congelado reduce el coste de entrenamiento y despliegue frente a un ajuste completo del modelo base. No obstante, el propio autor advierte de que su rendimiento en ranking de URLs es inferior al del modelo compacto URLGate Init en el mismo protocolo de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de rango 64 sobre modelo base transformer multimodal congelado (kanana-2-v-decide-3b) |
| Parametros totales | 327.680 parámetros matriciales del adaptador (más escala y sesgo por tarea); el modelo base no se redistribuye |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ko |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador opera sobre el modelo base congelado `kakaocorp/kanana-2-v-decide-3b-2611`, fijado en la revisión `12820d654ed9789a0f7f48daeee1703c3483c464`. La innovación técnica consiste en mantener congelados los embeddings de decisión de 2.560 dimensiones del modelo base y aprender únicamente un adaptador residual compartido de rango 64 que ajusta las distancias entre los embeddings de estado y de respuesta. El adaptador tiene 327.680 parámetros matriciales más pequeños términos de escala y sesgo específicos por tarea.

El entrenamiento utiliza 12.000 ejemplos de PhreshPhish y 8.400 ejemplos de KLUE YNAT, separados en roles de entrenamiento, desarrollo y calibración. El entrenamiento por gradiente emplea 8.000 ejemplos de PhreshPhish y 7.000 de KLUE, reservando 4.000 y 1.400 para desarrollo y calibración. Las tareas de phishing y noticias comparten un espacio residual, mientras que la regla de selección de salida se congela a partir del split de calibración antes de la evaluación oficial. Para la tarea `domain`, se usa por defecto la salida congelada del modelo base porque el adaptador no mostró una ventaja consistente en el split de calibración.

## Capacidades

- Detección de phishing: devuelve una distribución de probabilidad sobre `false` y `true` a partir de una cadena con formato `URL: ...\nOffline page text: ...`.
- Clasificación temática de noticias coreanas: devuelve una distribución sobre las siete etiquetas KLUE YNAT (`it_science`, `economy`, `society`, `life_culture`, `world`, `sports`, `politics`).
- Interfaz de probabilidad tipada para consumo por código de política downstream o revisión humana.
- Procesamiento de texto offline: no realiza peticiones de red, renderizado de navegador ni ejecución de scripts.
- Soporte multilingüe limitado a inglés y coreano.
- No incluye etiqueta específica de finanzas ni conjunto de entrenamiento financiero; no debe presentarse como clasificador financiero.

## Casos de uso

- Filtrado de correo y mensajería: el modelo recibe la URL y el texto offline del cuerpo del mensaje para estimar la probabilidad de phishing antes de que el usuario interactúe con el enlace, integrándose en pasarelas de correo.
- Moderación de enlaces en foros y redes sociales: un colector aislado extrae el texto de la página y el adaptador devuelve una probabilidad que el sistema de moderación usa para encolar revisión humana o bloquear.
- Enriquecimiento de alertas SOC: el equipo de seguridad puede usar la probabilidad tipada como señal adicional en su pipeline de triaje, combinándola con el primer gate URLGate Init.
- Clasificación de titulares de prensa coreana: la tarea `domain` permite etiquetar titulares en una de las siete categorías KLUE YNAT para sistemas de recomendación o agregadores de noticias.
- Investigación reproducible en detección de phishing: el paquete distribuye solo el adaptador y métricas agregadas, lo que facilita replicar experimentos sobre PhreshPhish sin redistribuir pesos base.
- Evaluación de políticas de bloqueo: al no imponer un umbral de bloqueo, permite a cada despliegue calibrar el punto de corte según su tasa base y coste de falsos positivos.

## Benchmarks y rendimiento

Evaluación oficial de PhreshPhish (URL-only, 168.060 filas de test; 90.262 benignas y 28.476 de phishing):

| Modelo | AP | P@R=0.9 |
|---|---:|---:|
| Base | 0.7307 | 0.7704 |
| Shared adapter | 0.9101 | 0.8127 |

Evaluación de baja prevalencia:

| Tasa de phishing | AP base | AP adaptador | P@R=0.9 base | P@R=0.9 adaptador |
|---:|---:|---:|---:|---:|
| 0,05% | 0.0057 | 0.0309 | 0.0057 | no disponible en la información proporcionada |

El adaptador mejora sustancialmente sobre su base congelada, pero queda por debajo de URLGate Init en el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base kanana-2-v-decide-3b, que no se redistribuye en este repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True`, `dtype=torch.bfloat16` y el paquete `kanana_urlgate_decide`; el ejemplo de la model card usa CUDA si está disponible y cae a CPU en caso contrario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Entrada | Rol | AP (PhreshPhish) | Licencia |
|---|---|---|---:|---|
| URLGate-Init-0.1-0.5M | URL string | Primer gate por defecto y modelo URLGate más fuerte en el protocolo compartido | no disponible en la información proporcionada (superior al adaptador según el autor) | no disponible |
| URLGate-Static-0.1-Hybrid | URL + snapshot HTML no ejecutable | Señal opcional de contenido estático | no disponible | no disponible |
| Kanana-URLGate-Decide-3B | URL + texto de página offline opcional | Probabilidad tipada para política y revisión downstream | 0.9101 | kanana-open-license |
| URLGate-Init-0.1-0.5M-Legacy | URL string | Diseño de paquete archivado para reproducibilidad | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento inferior a URLGate Init en ranking de URLs bajo el mismo protocolo PhreshPhish; debe usarse como capa de decisión downstream, no como reemplazo del detector de primera etapa.
- No impone umbral de bloqueo: cada despliegue debe calibrarlo según su tasa base y coste de falsos positivos.
- No realiza peticiones de red, renderizado ni ejecución de scripts; requiere un colector aislado externo para obtener el texto offline.
- No incluye etiqueta ni conjunto de datos financiero; no debe presentarse como clasificador financiero.
- Idiomas limitados a inglés y coreano.
- El repositorio no redistribuye los pesos del modelo base; el despliegue depende de la disponibilidad y licencia de `kakaocorp/kanana-2-v-decide-3b-2611`.
- Licencia kanana-open-license: revisar términos para uso comercial.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-URLGate-Decide-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Listado de modelos del autor: https://huggingface.co/orqan137
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
