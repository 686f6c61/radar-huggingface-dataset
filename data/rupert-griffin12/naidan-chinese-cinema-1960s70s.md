# Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s

## Resumen

Naidan-Chinese-Cinema-1960s70s es un LoRA de estilo visual para generacion de imagenes por difusion, publicado por el usuario Rupert-Griffin12 bajo la familia de estilos "Naidan". El adaptador reproduce la estetica de las peliculas narrativas de la China continental de las decadas de 1960 y 1970, con enfasis en personajes masculinos adultos jovenes (18-24 anos), vestuario de algodon en tonos azul, gris y verde, y escenarios de epoca como fabricas, comunas de produccion, aldeas pesqueras, escuelas rurales, estaciones de tren y hogares sencillos.

El modelo esta disenado para su uso sobre el checkpoint Krea 2 (el autor cita `darkbeast3_krea2_fp8` en los ajustes de ejemplo) y se distribuye como archivo unico de safetensors de 234,7 MB dentro de un repositorio de 0,2 GB, compatible con ComfyUI y con el ecosistema de archivos de difusion individuales. La activacion se realiza mediante la palabra de disparo `cn6070cinema`.

Su relevancia es de nicho: no es un modelo de proposito general, sino un recurso de direccion de arte para produccion visual coherente de epoca (vestuario, arquitectura, utileria y luz ambiental), con dos variantes cromaticas —blanco y negro de gama completa con grano fino, y color de epoca con tonos calidos y suavizado de copia fotografica— entrenadas a partir de un conjunto de 150 imagenes sinteticas con descripciones en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de texto a imagen; libreria `diffusion-single-file` |
| Parametros totales | no disponible (archivo de pesos de 234,7 MB; no se declara el rango ni el numero de capas adaptadas) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de difusion de texto a imagen) |
| Tipos de cuantizacion | no disponible; el archivo se distribuye en safetensors y el autor recomienda un checkpoint base en FP8 (`darkbeast3_krea2_fp8`) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (campo `license: other` con `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (`cn6070cinema--v3389818.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo de difusion base (Krea 2) sin modificar los pesos originales. El repositorio se etiqueta como `diffusion-single-file`, lo que indica que el adaptador se carga como archivo unico en flujos de trabajo tipo ComfyUI. El autor no publica detalles sobre el rango del adaptador, las capas objetivo ni la funcion de perdida empleada.

El conjunto de entrenamiento esta formado por 150 imagenes sinteticas originales —75 en blanco y negro y 75 en color— con 150 descripciones en ingles, a una resolucion original de 1448 x 1086 (proporcion 4:3). Las escenas representan momentos narrativos explicitos (trabajo, estudio, conversacion, espera) filmados en plano medio y plano general a altura de ojos, con profundidad ambiental legible. Las imagenes en blanco y negro enfatizan gamas de gris completas, detalle optico suave y grano fino; las de color combinan piel ligeramente calida, algodon azul verdoso y entornos ocres con iluminacion de clave y relleno amplia y una leve blandura de copia de epoca. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo que no aplica a este tipo de adaptador.

## Capacidades

- Generacion de imagenes de texto a imagen condicionada por la palabra de disparo `cn6070cinema`.
- Reproduccion de la estetica cinematografica china de 1960-1970: vestuario (chaquetas de trabajo, camisas, pantalones rectos, ropa acolchada de invierno), arquitectura y utileria de epoca.
- Dos registros cromaticos diferenciados: blanco y negro con grano fino y color de epoca con suavizado de copia.
- Composicion guiada: encuadre 4:3, planos medios y generales a altura de ojos, profundidad ambiental legible y relacion personaje-entorno.
- Representacion de personajes masculinos adultos jovenes (18-24 anos) con pelo corto sencillo y rostros naturales.
- Escenarios de epoca: distritos fabriles, comunas de produccion, aldeas pesqueras, escuelas rurales, estaciones de tren, embarcaderos y viviendas modestas.
- Prompts en chino y en ingles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio: es un adaptador de generacion de imagen.

## Casos de uso

- Direccion de arte para ficcion de epoca: generar fotogramas de referencia (look frames) con `cn6070cinema` para vestuario, arquitectura y utileria antes de rodar o de producir arte conceptual.
- Preproduccion de cortometrajes o documentales dramatizados: obtener planos de continuidad coherentes en 4:3 y en dos registros (blanco y negro frente a color) para decidir el tratamiento fotografico.
- Diseno de portadas y material grafico editorial: ilustraciones de estilo cine clasico chino para libros, articulos o carteles, con control del grano y de la paleta.
- Creacion de assets para videojuegos o experiencias narrativas ambientadas en la China rural y fabril de los anos sesenta y setenta: fondos, retratos de personajes y props de epoca.
- Prototipado de storyboards: generar secuencias de planos medios y generales con acciones narrativas claras (trabajo, estudio, conversacion) para presentar a clientes o equipos.
- Restauracion estilistica y homogeneizacion de material grafico: aplicar una estetica de copia de epoca consistente a ilustraciones o renders modernos dentro de un flujo en ComfyUI.
- Experimentacion en investigacion sobre adaptadores LoRA de estilo: el caso sirve como ejemplo de entrenamiento de estilo con un dataset sintetico pequeno (150 imagenes) y descripciones en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Al ser un LoRA, el consumo lo determina el checkpoint base Krea 2, no el adaptador (234,7 MB). Con un checkpoint en FP8 como el citado por el autor, se requiere una GPU con memoria suficiente para el modelo base completo; el autor no publica cifras.
- GPU recomendadas: no disponible. El autor solo documenta el uso del checkpoint `darkbeast3_krea2_fp8`.
- Compatibilidad con GPU de consumo: no disponible; depende por completo del modelo base Krea 2, cuyos requisitos no se detallan en la informacion proporcionada.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` y libreria `diffusion-single-file`); no se documentan otros entornos como Diffusers, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. Los ajustes de ejemplo registrados son 28 pasos, CFG 1.35, sampler Euler con schedule simple y fuerza de LoRA 0.85 sobre `darkbeast3_krea2_fp8`.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables de la misma categoria (LoRA de estilo cinematografico chino de epoca). A modo de referencia estructural, cualquier comparativa deberia hacerse frente a otros LoRA de estilo de la misma familia "Naidan" del autor, para los que no hay datos disponibles en esta informacion.

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Chinese-Cinema-1960s70s | LoRA de estilo cinematografico | no disponible (archivo de 234,7 MB) | no aplica | no disponible | mitnc-1.0 | Hugging Face y Civitai |
| Alternativas de estilo cine chino de epoca | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un LoRA, no un modelo autonomo: sin el checkpoint base Krea 2 no genera imagenes. Cualquier cambio en el modelo base altera el resultado.
- El conjunto de entrenamiento es sintetico (150 imagenes generadas) y de tematica muy acotada: personajes masculinos jovenes de 18-24 anos y entornos rurales, fabriles y domésticos de la China de 1960-1970. Fuera de ese dominio el estilo puede degradarse o no aplicarse.
- Riesgo de alucinacion visual y de anacronismos: al no existir garantia de fidelidad historica en vestuario, rotulos o arquitectura, el material generado no debe presentarse como documental ni como referencia historica verificada.
- Sesgos potenciales derivados de un dataset estrecho: representacion limitada de mujeres, de personas mayores, de minorias etnicas y de entornos urbanos grandes; el autor describe explicitamente un enfoque en hombres adultos jovenes.
- Licencia `mitnc-1.0` publicada bajo `license: other`: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que no se detallan en la informacion disponible las restricciones concretas (por ejemplo, condiciones No Commercial).
- Dependencia de la palabra de disparo `cn6070cinema`: omitirla reduce la activacion del estilo; los ejemplos con otros LoRA cargados simultaneamente (marcados con "+") usan fuerza 0.85 para este archivo.
- La ficha se apoya en informacion de la model card del autor; no hay evaluaciones independientes ni metricas de calidad publicadas.
- El contenido generado en blanco y negro o color imita copias de epoca; conviene avisar al publico de que se trata de imagenes sinteticas y no de fotogramas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s/resolve/main/cn6070cinema--v3389818.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3389818
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2989533
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Cine y etalonaje: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-cinema
- Modelo en Civitai: https://civitai.com/models/2989533?modelVersionId=3389818
- Ejemplos en Civitai: https://civitai.com/images/144946058, https://civitai.com/images/144946118, https://civitai.com/images/144946061, https://civitai.com/images/144946099, https://civitai.com/images/144946103
- Imagenes de ejemplo: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/144946058.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/144946118.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/144946061.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/144946099.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/144946103.jpg
