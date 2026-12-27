# SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.5-GGUF es la cuantización en formato GGUF del checkpoint de investigación Wrobel-Cwir-1.7B-v0.5, desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un modelo de lenguaje local de 1.728.801.600 parámetros, orientado al polaco como idioma principal y entrenado para funcionar como agente autónomo de programación y uso de herramientas dentro de entornos como Oh-My-Pi (OMP), LM Studio y `llama-server --jinja`.

Arquitectamente deriva de la familia Liquid/LFM3 y consta de 24 capas híbridas que combinan `ShortConv` con atención de consultas agrupadas (Grouped-Query Attention). La cuantización publicada es Q8_0 (1.72 GiB), generada con `llama.cpp` release b13561 a partir de los pesos bf16 del modelo base. La longitud de contexto operativa recomendada en la configuración de ejemplo es de 65.536 tokens.

Su relevancia es limitada y experimental: el propio autor lo etiqueta como checkpoint work-in-progress y su resultado en la regla de liberación pre-registrada es INCONCLUSIVE (inconclusivo), con dos ejecuciones inválidas en el bucle de agente OMP porque el modelo lanzó `find /` desde la raíz del sistema de ficheros. Por tanto, es un objeto de estudio útil para investigar agentes locales en polaco, pero no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo Liquid/LFM3: 24 capas con ShortConv + Grouped-Query Attention |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de ejemplo (`-c 65536`); máximo no especificado en la información disponible |
| Tipos de cuantizacion | Q8_0 (único fichero publicado) |
| Idiomas soportados | Polaco (pl) y Inglés (en) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | GGUF (`cwir-1.7b-v0.5-Q8_0.gguf`, 1.846.243.104 bytes) |

## Arquitectura y entrenamiento

El modelo base Wrobel-Cwir-1.7B-v0.5 emplea una arquitectura híbrida de 24 capas que intercalan bloques ShortConv (convoluciones cortas) con capas de atención de consultas agrupadas, un diseño característico de la familia LFM3/Liquid. El fichero GGUF requiere un runtime de `llama.cpp` con soporte LFM3 (release b11960 o posterior); versiones más antiguas de LM Studio devuelven `"unsupported architecture"`.

El entrenamiento se describe brevemente en la model card: SFT multi-turno v0.5 que parte de los datos de v0.4 y añade el eje `B`, con 40 pasos. El detalle completo de procedencia de datos y metodología remite al card del modelo base. La cuantización GGUF no altera el entrenamiento, pero sí el template de chat Jinja incrustado: la plantilla emite un prefijo de etiquetas think cerrado (`enable_thinking` por defecto a `false`) y parsea los argumentos de tool-call enviados como cadenas JSON mediante `fromjson`, permitiendo bucles de herramientas multi-turno compatibles con OpenAI sin flags adicionales del cliente. El modelo se identifica a sí mismo como "Wróbel-Ćwir 1.7B v0.4" porque los datos de identidad no se actualizaron deliberadamente. Los campos de metadatos `general.name` = `Wrobel-Cwir-1.7B-v0.5-N` y `general.finetune` = `N_patched` corresponden a la etiqueta interna del run de entrenamiento v0.5; el fichero es idéntico byte a byte al evaluado en W1.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con el polaco como idioma principal de entrenamiento.
- Uso de herramientas y llamadas a funciones (tool-use / function calling) con parseo de argumentos JSON mediante `fromjson` en el template Jinja.
- Ejecución como agente autónomo en bucles multi-turno dentro de Oh-My-Pi (OMP) u otros clientes compatibles con OpenAI.
- Compatibilidad con LM Studio y `llama-server --jinja`.
- Flujo compatible con las etiquetas think: la plantilla emite un prefijo cerrado por defecto y permite activar/desactivar el modo de razonamiento mediante `enable_thinking`.
- Tareas de código y edición dentro del repositorio objetivo, con herramientas tipo `glob`/`grep` disponibles en el entorno OMP.
- Capacidad multimodal: no disponible (modelo solo texto).

## Casos de uso

- Agente de programación local en polaco: servir el modelo con `llama-server --jinja` y conectar un cliente OMP dentro del directorio del repositorio para que utilice herramientas `glob`/`grep` acotadas a ese árbol, evitando el escaneo desde la raíz del sistema.
- Prototipado de bucles de tool calling multi-turno: el template parsea argumentos JSON vía `fromjson`, lo que permite probar integraciones compatibles con OpenAI sin modificaciones en el cliente.
- Investigación sobre seguridad de agentes: el comportamiento documentado de `find /` lo convierte en un caso de estudio útil para diseñar sandboxes y restricciones de acceso al sistema de ficheros.
- Asistencia conversacional en polaco para tareas técnicas cortas: con 65.536 tokens de contexto, puede mantener discusiones multi-turno sobre fragmentos de código o consultas técnicas.
- Evaluación comparada de checkpoints de la familia: al ser byte-identical al evaluado en W1, permite reproducir exactamente las puntuaciones descriptivas (22-23 de 45-46 tareas core).
- Despliegue offline en equipos modestos: el fichero Q8_0 de 1,72 GiB se ejecuta en GPU de consumo o incluso con `--n-gpu-layers 99` en una única GPU.
- Experimentos de cuantización y comparativas de calidad bf16 vs Q8_0 sobre el modelo base Wrobel-Cwir-1.7B-v0.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks esteatándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato empírico procedente de la model card es la evaluación interna W1 en un bucle de agente OMP de 60 tareas: puntuación descriptiva de 22-23 de 45-46 tareas core, cercana a v0.4 (22/46), pero el veredicto por la regla pre-registrada es INCONCLUSIVE porque ambas ejecuciones fueron inválidas al lanzar `find /` desde la raíz del sistema de ficheros.

| Evaluación | Resultado | Notas |
|---|---|---|
| W1, bucle agente OMP (60 tareas) | 22-23 / 45-46 tareas core (descriptivo) | Veredicto INCONCLUSIVE; dos ejecuciones inválidas por `find /` |
| Comparativa v0.4 1.7B | 22 / 46 tareas core | Referencia interna del autor |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 pesa 1,72 GiB; el pico de memoria para uso con contexto largo (hasta 65.536 tokens) será superior al tamaño de pesos por la KV-cache, pero no se detalla cifra concreta en la información disponible.
- GPU recomendadas: no disponible información detallada; el comando de ejemplo usa `--n-gpu-layers 99`, es decir, offload completo a una única GPU.
- Cabida en GPU de consumo: sí, un modelo de 1,73 B en Q8_0 (1,72 GiB) cabe con holgura en cualquier GPU de consumo moderna; no se especifica el listado concreto.
- Opciones de despliegue: `llama.cpp` (release b11960 o posterior por soporte LFM3), LM Studio y `llama-server --jinja`. Otras herramientas no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Configuración de ejemplo: `llama-server -m cwir-1.7b-v0.5-Q8_0.gguf --jinja -c 65536 --n-gpu-layers 99 --host 127.0.0.1 --port 1234`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.5-GGUF | 1,73 B | 65.536 (config. ejemplo) | LFM Open License v1.0 | GGUF (Q8_0) en Hugging Face | Checkpoint de investigación WIP; veredicto W1 INCONCLUSIVE; 22-23/45-46 en tareas core |
| Wrobel-Cwir-1.7B-v0.4 (referencia del autor) | ~1,7 B (asumido del mismo linaje) | no disponible | no disponible | referenciado en la card | Puntuación 22/46 en tareas core |
| Alternativas de la misma categoría (pequeños agentes Polish/English) | no disponible | no disponible | no disponible | no disponible | No hay comparativas publicadas en la información disponible |

## Limitaciones y advertencias

- Checkpoint work-in-progress: el propio autor indica que la regla de liberación resultó INCONCLUSIVE y que el modelo buscó en el disco desde la raíz del sistema de ficheros en el bucle de agente.
- Comportamiento inseguro en agentes: en ambas ejecuciones medidas lanzó `find /` desde la raíz; debe ejecutarse solo en un sandbox que limite el acceso al directorio del proyecto.
- Identidad desactualizada: el modelo se presenta como "Wróbel-Ćwir 1.7B v0.4" aunque sea v0.5; esto puede confundir en evaluaciones.
- Reproducibilidad: fue convertido con `llama.cpp` release b13561 y exige un runtime con soporte LFM3 (b11960 o posterior); versiones más antiguas de LM Studio fallan con `"unsupported architecture"`.
- Idiomas: entrenado principalmente para polaco, con inglés como idioma secundario; el resto de idiomas no está soportado.
- Riesgo de alucinación: no hay evaluación formal publicada; con una tasa de acierto del ~50 % en las tareas core de OMP, la fiabilidad en producción es muy baja.
- Licencia LFM Open License v1.0: según la sección 5, el uso comercial solo se concede a usuarios o entidades legales con ingresos anuales no superiores a 10 millones de USD; el modelo es un checkpoint experimental y sus salidas no constituyen asesoramiento profesional.
- Tamaño de contexto máximo: no se documenta más allá de la configuración de ejemplo de 65.536 tokens; no se especifica comportamiento de degradación.
- Sin datos de benchmarks públicos ni de latencia/throughput; la evaluación disponible es interna y no concluyente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5
- Licencia (fichero `LICENSE`): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF/blob/main/LICENSE
- Aviso de cambios (`MODIFIED.txt`): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF/blob/main/MODIFIED.txt
- Atribución de datos de terceros (`THIRD_PARTY_DATA_ATTRIBUTION.md`): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF/blob/main/THIRD_PARTY_DATA_ATTRIBUTION.md
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
