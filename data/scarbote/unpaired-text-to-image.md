# Scarbote/unpaired-text-to-image

## Resumen

Scarbote/unpaired-text-to-image es un proyecto academico de fin de master (ECE Paris MSc2 AI) publicado en Hugging Face bajo el identificador de Scarbote. Resuelve un problema poco habitual: entrenar un modelo texto-a-imagen cuando no existen pares anotados imagen-descripcion. Para ello entrena por separado dos codificadores JEPA (uno sobre fotos reales MPI3D de 64x64 y otro sobre descripciones textuales de las 648 configuraciones del catalogo), alinea ambos espacios mediante geometria con 18 imagenes etiquetadas a mano, y genera la imagen con un modelo de difusion condicionada.

El sistema completo se compone de tres piezas: los codificadores JEPA mas un mapa texto-a-imagen (`mapping.pt`), un U-Net de difusion de 64 canales con 25 millones de parametros entrenado durante 150.000 pasos, y un modelo de lenguaje pequeno (`Qwen3.5-0.8B` afinado con 22.594 peticiones en frances) que interpreta una solicitud libre en frances y decide generar, preguntar o rechazar. El repositorio ocupa 2,2 GB y contiene pesos en formato PyTorch (`.pt`), no safetensors ni GGUF.

Su relevancia es fundamentalmente metodologica: demuestra que la alineacion de espacios latentes entre modalidades (estilo JEPA) permite aprender una correspondencia texto-imagen sin pares supervisados, algo relevante para dominios cerrados con catalogos de atributos finitos como el que aqui se usa. El alcance es deliberadamente acotado: solo genera fotos de un brazo robotico de laboratorio con cinco atributos discretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion condicional con U-Net (64 canales, dos bloques por nivel, atencion) + dos codificadores JEPA (imagen y texto) + mapa de alineacion geometrica + LM para interpretacion de peticiones |
| Parametros totales | 25 M en el U-Net de difusion final (`d64_b2a_cos.pt`); 100 M en la variante `d128_b2a_cos.pt`; `small_lm` basado en Qwen3.5-0.8B (0,8 B). Total del sistema no disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (el LM deriva de Qwen3.5-0.8B; longitud de contexto no indicada en la model card) |
| Tipos de cuantizacion | No disponible (pesos `.pt` en punto flotante PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | Frances (`fr`) |
| Licencia | No disponible para el repositorio; MPI3D-real es CC BY 4.0 y la base de `small_lm` (Qwen/Qwen3.5-0.8B) es Apache-2.0 |
| Formato de pesos | `.pt` (pickle de PyTorch); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El entrenamiento emplea el dataset MPI3D-real (fotos de 64x64 de un brazo robotico en 648 configuraciones definidas por cinco atributos). Se entrenan dos codificadores JEPA de forma independiente: `image_jepa.pt` sobre las imagenes reales y `text_jepa_0.pt` / `text_jepa_1.pt` sobre las descripciones textuales del catalogo. Las dos semillas del codificador de texto sirven como filtro de acuerdo: solo se consideran pares texto-imagen aquellos en los que ambos codificadores coinciden (512 pares, con 18 anclas etiquetadas a mano), y sobre esos pares se ajusta `mapping.pt` mediante geometria. El modelo de difusion es un U-Net con atencion y dos bloques por nivel que se entrena condicionado en ese espacio de texto proyectado.

La version final `d64_b2a_cos.pt` (25 M de parametros) se entreno 150.000 pasos con programacion de tasa de aprendizaje coseno; existen variantes intermedias y comparativas: `d64_b2a_mean.pt` (misma arquitectura, tasa constante), `d128_b2a_cos.pt` (128 canales, 100 M de parametros, 180.000 pasos en H100, resultado inferior al final) y `diffusion_64.pt` (noviembre, 64 canales sin atencion, DDPM). Se incluyen dos clasificadores de atributos: `classifier.pt` para comprobaciones en la API de inferencia y `judge.pt`, separado, usado solo para evaluar. El LM `small_lm/` es un Qwen3.5-0.8B afinado sobre 22.594 peticiones en frances y decide entre generar, preguntar o rechazar; la model card no detalla la tecnica de ajuste (SFT, DPO u otra).

## Capacidades

- Generacion de imagenes de 64x64 de un brazo robotico de laboratorio en las 648 configuraciones de MPI3D-real.
- Interpretacion de peticiones libres en frances con decisiones de generar, preguntar o rechazar.
- Generacion condicionada por cinco atributos discretos (hoja exacta de cinco campos).
- Filtro de acuerdo entre dos codificadores de texto que descarta pares inconsistentes.
- Evaluacion automatizada de atributos mediante `judge.pt` (98,3 % de acierto en fotos reales).
- No dispone de tool calling, agentes, razonamiento multi-paso documentado, vision de entrada, audio ni capacidades multilingues distintas del frances.
- La model card menciona que los modelos "no tienen uso fuera de este catalogo".

## Casos de uso

- Validacion de un protocolo de aprendizaje sin pares: reproducir el pipeline JEPA + difusion + alineacion geometrica para medir si funciona en un dominio cerrado con 648 configuraciones, usando los checkpoints y `judge.pt` como referencia.
- Investigacion sobre alineacion de modalidades: estudiar el mapa `mapping.pt` ajustado en 512 pares y 18 anclas para entender como se comporta la geometria del espacio de texto frente al de imagen.
- Pruebas de evaluacion de modelos generativos en entornos controlados: usar las 65 configuraciones reservadas y 64 imagenes por configuracion como banco de pruebas reproducible con metrica de distancia de Frechet propia (`judge.pt`), sabiendo que no es comparable con FID de Inception.
- Demostrar la incorporacion de un LM pequeno como capa de decision en interfaces de generacion: comparar `small_lm` (145/150 peticiones correctas), Qwen3.5-0.8B sin ajuste (8/150), Qwen4-35B-A3B (135/150) y la cascada (146/150 con 2,7 % derivaciones al modelo grande).
- Prototipo educativo sobre difusion condicionada: el U-Net de 25 M de parametros y los scripts de entrenamiento sirven como ejemplo didactico de DDPM/DDIM y guiado por clasificador (guidance 2, DDIM 50 pasos).
- Experimentos de filtrado por acuerdo de codificadores: reutilizar la doble semilla del codificador de texto para detectar pares contradictorios en otros catalogos etiquetados de forma parcial.

## Benchmarks y rendimiento

Resultados medidos en 65 configuraciones reservadas, 64 imagenes cada una, DDIM con 50 pasos y guidance 2, evaluados por `judge.pt` (98,3 % en fotos reales), con un sorteo de ancla. La distancia de Frechet se calcula en el espacio de caracteristicas de `judge.pt`, no con Inception, por lo que **no es comparable con valores FID publicados**.

| Modelo | Cinco atributos correctos | Distancia de Frechet (suelo 212) |
|---|---|---|
| `diffusion_64.pt`, DDPM 1000 pasos | 87,4 % | 1759 |
| `d64_b2a_mean.pt`, filtro de acuerdo | 96,1 % | 500 |
| `d64_b2a_cos.pt`, filtro de acuerdo | 96,8 % | 494 |
| `d64_b2a_cos.pt`, pares reales (cota) | 97,9 % | 501 |
| `d128_b2a_cos.pt`, filtro de acuerdo | 94,6 % | 497 |

Lectura de 150 peticiones de prueba congeladas (hojas exactas de cinco campos): reglas lexicas 121, Qwen3.5-0.8B sin ajuste 8, `small_lm` sola 145, Qwen4-35B-A3B sola 135, cascada de ambos 146 con el 2,7 % de peticiones derivadas al modelo grande.

## Requisitos de hardware

- VRAM estimada: no se publica un dato de inferencia. El U-Net final tiene 25 M de parametros y los codificadores JEPA son pequenos; el cuello de botella de memoria es `small_lm` (0,8 B), que en punto flotante de 16 bits supone aproximadamente 1,6 GB de pesos mas activaciones, no confirmado por el autor.
- GPU recomendadas: no hay tabla de pruebas. El autor indica que `d128_b2a_cos.pt` se entreno en una H100; para inferencia no recomienda hardware concreto.
- GPU de consumo: el sistema completo (25 M + 0,8 B) cabe en cualquier GPU de consumo con 8-16 GB, aunque no se documentan pruebas.
- Despliegue: el repositorio acompaña una API FastAPI (`uvicorn api:app`) y una interfaz Streamlit (`app.py`) gestionadas con `uv`, mas la descarga de checkpoints mediante `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se cita la configuracion de inferencia de difusion (DDIM 50 pasos, guidance 2).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El autor solo compara contra variantes internas del propio proyecto (`diffusion_64.pt`, `d64_b2a_mean.pt`, `d128_b2a_cos.pt`) y, para la tarea de lectura de peticiones, contra Qwen3.5-0.8B sin ajuste y Qwen4-35B-A3B.

| Modelo | Parametros (difusion) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `d64_b2a_cos.pt` (final) | 25 M | no disponible | 96,8 % atributos, 494 Frechet propia | no disponible | Hugging Face, repo publico |
| `d64_b2a_mean.pt` | 25 M | no disponible | 96,1 %, 500 | no disponible | Hugging Face |
| `d128_b2a_cos.pt` | 100 M | no disponible | 94,6 %, 497 | no disponible | Hugging Face |
| `diffusion_64.pt` (noviembre) | no indicado | no disponible | 87,4 %, 1759 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo genera imagenes de un brazo robotico de laboratorio en 648 configuraciones; el autor afirma explicitamente que los modelos no tienen uso fuera de este catalogo.
- Resolucion fija de 64x64, insuficiente para la mayoria de aplicaciones reales.
- Solo frances: el LM de peticiones y los descripciones del catalogo estan en `fr`.
- Licencia del repositorio no declarada (es un riesgo para uso comercial; los componentes heredan CC BY 4.0 para el dataset y Apache-2.0 para la base de `small_lm`).
- Riesgo de alucinacion en el LM de entrada: pese a una precision de 145/150 con `small_lm`, las peticiones de test se escribieron con un modelo de lenguaje, no con usuarios reales.
- La metrica de calidad (distancia de Frechet en el espacio de `judge.pt`) no es comparable con FID publicado; el suelo de referencia es 212.
- Los pesos estan en `.pt` (pickle de PyTorch), lo que requiere cargar codigo de confianza y no se integran con runtimes estandar como llama.cpp o vLLM.
- Los benchmarks de evaluacion se midieron con un unico sorteo de ancla; no hay intervalos de confianza ni pruebas repetidas.
- Proyecto academico con 0 descargas y 1 like en el momento de la consulta: mantenimiento y soporte no garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Scarbote/unpaired-text-to-image
- Codigo, informe y evidencias: https://github.com/PhilV1tt/unpaired-text-to-image
- Dataset MPI3D-real: https://huggingface.co/datasets/waleedgondal/mpi3d
- Modelo base del LM: https://huggingface.co/Qwen/Qwen3.5-0.8B
