# Parnote/gemma-4-e2b-uncensored-GGUF

## Resumen

Parnote/gemma-4-e2b-uncensored-GGUF es una cuantizacion GGUF del modelo prithivMLmods/gemma-4-E2B-it-Uncensored-MAX, un fine-tune sin censura (mediante tecnica de abliteration) de la arquitectura Gemma 4 E2B de Google. El trabajo de cuantizacion lo firma el usuario Parnote, dentro de lo que denomina "Parnote Studio", y esta orientado a la inferencia en CPU mediante un motor propio (src/gemma.cpp) integrado en la aplicacion parnote-studio. El repositorio contiene un unico fichero de pesos de 3,13 GiB.

El modelo resuelve el problema de disponer de una variante de Gemma 4 E2B con las capas de rechazo atenuadas, empaquetada en un formato que el motor de Parnote Studio puede cargar directamente sin conversion adicional. La cuantizacion emplea un esquema mixto: Q4_0 para todas las matrices de multiplicacion, Q6_K para los tensores de embedding (token_embd.weight y per_layer_token_embd.weight) y F16 para per_layer_model_proj.weight, buscando paridad exacta de tipos de tensor con el cargador interno de Gemma 4 E2B de Prospero.

Por su tamano (4.647.450.147 parametros segun los safetensors del modelo base) y su licencia Apache-2.0, es un candidato razonable para experimentacion local en CPU y para despliegues ligeros donde se prioriza el control sobre el filtrado de contenido. No obstante, el repo tiene cero descargas y cero likes en el momento de la consulta, y la model card es muy escueta en cuanto a datos de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4 E2B de Google); detalles de atencion no disponibles |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (matmuls), Q6_K (token_embd.weight y per_layer_token_embd.weight), F16 (per_layer_model_proj.weight) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero parnote-gemma-4-e2b-uncensored-q4_0.gguf, 3,13 GiB) |

## Arquitectura y entrenamiento

La arquitectura de base es Gemma 4 E2B de Google, un transformer de aproximadamente 4.650 millones de parametros. El modelo del que deriva esta cuantizacion, prithivMLmods/gemma-4-E2B-it-Uncensored-MAX, es un fine-tune "uncensored" obtenido mediante abliteration, una tecnica que modifica los pesos para reducir la direccion de rechazo aprendida durante el alineamiento. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

La aportacion tecnica de este repositorio es exclusivamente la cuantizacion: se parte de un GGUF en F16 y se genera un GGUF mixto con Q4_0, Q6_K y F16 seleccionados tensor a tensor para que coincidan exactamente con los tipos esperados por el cargador de Gemma 4 E2B del motor de Parnote Studio (src/gemma.cpp). No se documentan innovaciones arquitectonicas propias ni cambios en el mecanismo de atencion.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y el pipeline asociado indican uso previsto como modelo de chat.
- Respuestas con menor filtrado de contenido: la abliteration reduce los rechazos, lo que permite abordar tematicas que el modelo original evitaba.
- Inferencia en CPU: el formato GGUF y el esquema Q4_0 estan pensados para ejecucion sin GPU en el motor de Parnote Studio.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse a traves de infraestructura de inferencia compatible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no se declaran en la model card).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Escritura creativa sin restricciones tematicas: el modelo puede generar narrativa que aborde violencia, terror o contenido adulto sin los rechazos tipicos del modelo alineado, gracias a la abliteration; util para autores que necesitan explorar esos generos.
- Prototipado de chat local en CPU: al estar en GGUF Q4_0 con 3,13 GiB, se puede cargar en el motor de Parnote Studio en equipos sin GPU dedicada, lo que facilita demos y pruebas offline.
- Investigacion sobre alineamiento y seguridad: sirve como contraste frente al Gemma 4 E2B original para estudiar como cambia el comportamiento al eliminar la direccion de rechazo.
- Generacion de dialogos para videojuegos o simulaciones: la ventana de contexto no esta documentada, pero el uso conversacional encaja en arboles de dialogo y NPCs con respuestas variadas.
- Analisis de textos sensibles: en entornos de investigacion (por ejemplo, moderacion o estudio de discurso extremo) donde un modelo censurado se niega a procesar el material de entrada.
- Despliegue embebido en aplicaciones de escritorio: el formato y el motor propios permiten integrar el modelo como componente de una app de escritorio sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (inferencia en CPU); para GPU, el fichero Q4_0 ocupa 3,13 GiB y requeriria aproximadamente 4-5 GB de VRAM incluyendo overhead de contexto.
- GPU recomendadas: no disponible en la model card; por tamano, cualquier GPU con 6 GB o mas de VRAM podria alojar la cuantizacion Q4_0, aunque el motor documentado es de CPU.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060), aunque no es el escenario validado por el autor.
- Opciones de despliegue: motor propio src/gemma.cpp de Parnote Studio (parnote-protocol/parnote-studio); otros runners GGUF no estan verificados en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Parnote/gemma-4-e2b-uncensored-GGUF | 4.647.450.147 | no disponible | Apache-2.0 | GGUF Q4_0/Q6_K/F16 | Cuantizacion para motor CPU propio; 0 descargas |
| prithivMLmods/gemma-4-E2B-it-Uncensored-MAX | 4.647.450.147 (heredado) | no disponible | no disponible | F16 GGUF (origen) | Modelo base sin cuantizar; misma abliteration |
| Gemma 4 E2B original (Google) | 4.647.450.147 (heredado) | no disponible | no disponible | safetensors/GGUF | Version alineada, con filtrado de rechazo activo |

## Limitaciones y advertencias

- La abliteration elimina parte de las salvaguardas del modelo original; puede producir contenido ofensivo, ilegal o danino sin aviso, lo que exige moderacion externa en produccion.
- Riesgo elevado de alucinacion: no hay evaluaciones publicadas de fidelidad factual y el fine-tune no documenta datos de entrenamiento.
- Idiomas y longitud de contexto no declarados: no se puede garantizar soporte multilingue ni un tamano de ventana concreto.
- La licencia Apache-2.0 se hereda del modelo base, pero conviene verificar que la cadena de fine-tunes (prithivMLmods y Parnote) respeta las condiciones de uso de Gemma 4 E2B de Google antes de un uso comercial.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo dia: no hay evidencia de validacion por la comunidad.
- La cuantizacion esta afinada para un motor concreto (src/gemma.cpp de Parnote Studio); su comportamiento en otros runners GGUF (llama.cpp, Ollama) no esta verificado y podria fallar por el esquema mixto de tipos de tensor.
- No hay informacion sobre sesgos especificos introducidos por la abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Parnote/gemma-4-e2b-uncensored-GGUF
- Modelo base del fine-tune: https://huggingface.co/prithivMLmods/gemma-4-E2B-it-Uncensored-MAX
- Repositorio del motor de inferencia: parnote-protocol/parnote-studio (referenciado en la model card, sin URL completa disponible)
