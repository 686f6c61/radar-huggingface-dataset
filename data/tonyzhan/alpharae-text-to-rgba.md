# TonyZhan/AlphaRAE-Text-to-RGBA

## Resumen

AlphaRAE Text-to-RGBA es un adaptador de generacion de imagenes texto-a-imagen que produce PNG transparentes de 256 x 256 pixeles con canal alfa real (RGBA), no una mascara post-procesada. Lo desarrolla TonyZhan y se construye sobre el modelo RAEv2 T2I K7 (checkpoint Step 50.000 EMA), al que se acopla una adaptacion DoRA de rango 32 que predice directamente tokens conjuntos de color y opacidad. El decodificador K7 General 256, congelado durante el entrenamiento, convierte la rejilla resultante en color de primer plano y alfa.

El problema que resuelve es la generacion de capas transparentes listas para composicion: la mayoria de los modelos texto-a-imagen solo generan RGB y obligan a recortar o segmentar a posteriori. AlphaRAE integra la opacidad en el propio espacio de tokens del diffusion transformer, de modo que la transparencia se predice de forma nativa durante el muestreo. La entrada de texto se codifica con Qwen3-0.6B con hasta 256 tokens.

Es relevante ahora porque propone una via ligera (27,6 millones de parametros aprendidos sobre una base congelada, 14,3 GB de descarga total) para un caso de uso hasta ahora resuelto con pipelines de segmentacion y matting. El alcance es reducido: solo ingles, resolucion fija de 256 x 256 y un repositorio con 0 descargas y 0 likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (base RAEv2 T2I K7) con adaptador DoRA para prediccion conjunta de color y opacidad |
| Parametros totales | 27.643.028 parametros aprendidos en el adaptador; el total de la base no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica; la entrada de texto admite hasta 256 tokens con Qwen3-0.6B |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible en la model card; consultar LICENSE.md del repositorio |
| Formato de pesos | safetensors (adaptador k7-general-dora.safetensors) y manifiesto JSON; inferencia con PyTorch |
| Resolucion de salida | 256 x 256, PNG sRGB de 8 bits con alfa recto (straight alpha) |
| Codificador de texto | Qwen3-0.6B, hasta 256 tokens |
| Decodificador | AlphaRAE K7 General 256, Step 10.800 EMA (congelado) |
| Base del adaptador | quandao10/raev2-t2i-flux2syn2m-dinov3l-k7, Step 50.000 EMA |
| Configuracion de muestreo de referencia | 50 pasos Euler, CFG 6, time shift 8, semilla 42 |

## Arquitectura y entrenamiento

La arquitectura es un diffusion transformer heredado de RAEv2 T2I K7 que reemplaza la prediccion puramente RGB por una prediccion conjunta de tokens de color y opacidad. Sobre la base congelada se aplica un adaptador DoRA de rango 32 y alpha 32 repartido en 212 proyecciones, con 27.643.028 parametros entrenables. El texto entra a traves de Qwen3-0.6B (256 tokens maximos). Tras el muestreo, el decodificador K7 General 256, tambien congelado, traduce la rejilla latente en color de primer plano y canal alfa explicito.

El adaptador se entreno hasta el paso 5.888 EMA sobre 16.344 capas con subtitulado, es decir, imagenes RGBA anotadas en lugar de pares RGB. El archivo del adaptador incluye la media y la desviacion tipica latente del conjunto de entrenamiento, y manifest.json registra el checksum, las revisiones exactas de los pesos base y los ajustes de muestreo. No se documentan en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO; dado que es un modelo de difusion condicionada por texto, esos pasos no son el mecanismo estandar de entrenamiento. Tampoco se documenta ninguna innovacion de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion texto-a-imagen en formato RGBA: produce PNG de 256 x 256 con canal alfa real y alfa recto, no una mascara binaria.
- Prediccion nativa de opacidad: el modelo predice la transparencia como parte del muestreo, sin etapa separada de segmentacion o matting.
- Generacion de mapas de opacidad consultables: la model card muestra pares de imagen RGBA y su canal alfa (ejemplos de llamas y medusa), donde el blanco indica opacidad total.
- Condicionamiento por texto en ingles: descripciones en ingles de hasta 256 tokens mediante Qwen3-0.6B.
- Composicion controlada por semilla: reproducible con semilla fija; la model card usa semilla 42 y advierte que la inferencia de imagen unica puede variar ligeramente en BF16 respecto a un lote de 16 prompts.
- Flujo de trabajo de linea de comandos: `python -m alpharae.v2 generate` con parametros de prompt, semilla y salida.
- No se documentan tool calling, function calling, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Diseno grafico y prototipado de activos: generar directamente recortes transparentes (objetos, humo, llamas, criaturas) listos para superponer en figuras, presentaciones o maquetas, evitando el paso de segmentacion manual.
- Composicion de escenas en videojuegos y animacion 2D: obtener sprites y elementos de particulas con alfa correcto para motores que esperan PNG con straight alpha.
- Creacion de stickers y emojis: producir iconos transparentes de 256 x 256 a partir de una descripcion, con semilla fija para repetir variantes aprobadas.
- Generacion de capas para edicion fotografica: fabricar elementos de primer plano (destellos, agua, velos) que se mezclan sobre una fotografia existente sin halos de recorte.
- Prototipado rapido de interfaz grafica: generar iconos y botones con transparencia para maquetas de UI antes de encargar arte final.
- Investigacion en generacion de imagenes con alfa: usar el adaptador como referencia reproducible (checkpoint, manifiesto y configuracion de muestreo publicados) para comparar metodos de prediccion de opacidad frente a pipelines de segmentacion.
- Reconstruccion y edicion de capas existentes: combinado con el modelo hermano AlphaRAE Reconstruction, reutilizar imagenes RGBA ya existentes en lugar de generarlas desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de calidad publicados son cualitativos: dos pares de ejemplos (llamas y medusa) generados con semilla 42, 50 pasos Euler, CFG 6 y time shift 8 en un lote de referencia de 16 prompts.

## Requisitos de hardware

- Espacio en disco: alrededor de 14,3 GB para los archivos del modelo en la primera ejecucion (base RAEv2 T2I K7, codificador Qwen3-0.6B, decodificador K7 General y adaptador). El repositorio del adaptador ocupa 0,1 GB.
- VRAM estimada: no disponible de forma explicita; el flujo de inferencia usa PyTorch y la model card menciona ejecucion en BF16. Por el tamano de los componentes (text encoder de 0,6B, diffusion transformer de 256 x 256 y decodificador congelado), se espera que la inferencia completa quepa en GPU de consumo de gama alta, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Opciones de despliegue: el unico camino documentado es el paquete Python del repositorio AlphaRAE (`python -m alpharae.v2 generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es logico al ser un modelo de difusion y no un LLM.
- Latencia y throughput: no disponibles. Los 50 pasos Euler y el CFG 6 implican dos pasadas por paso; no se publican tiempos.
- Nota sobre precision: la model card advierte que la inferencia de imagen unica en BF16 puede diferir ligeramente de los resultados de lote mostrados.

## Comparativa con modelos similares

No se dispone de datos de rendimiento, licencia ni parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa numerica no esta disponible. Se puede ofrecer la comparacion estructural siguiente:

| Aspecto | AlphaRAE Text-to-RGBA | AlphaRAE Reconstruction | AlphaRAE-ImageNet |
|---|---|---|---|
| Tarea | Texto a RGBA | Imagen a RGBA (reconstruccion de capas) | Generacion condicionada por IDs de clase numericos |
| Entrada | Prompt en ingles (hasta 256 tokens) | Imagen existente | Identificador de clase |
| Salida | PNG 256 x 256 con alfa recto | Capa RGBA reconstruida | Imagen RGBA |
| Base | RAEv2 T2I K7, DoRA rango 32 | Decodificador K7 General 256 | no disponible |
| Licencia | no disponible | no disponible | no disponible |

Otros generadores texto-a-imagen de proposito general (difusion RGB) no producen canal alfa nativo, pero no hay datos en la informacion disponible para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Alcance de idioma: solo ingles; no hay soporte documentado de otros idiomas.
- Resolucion fija de 256 x 256: no se documenta escalado nativo ni generacion a mayor resolucion; el aumento de tamano requeriria interpolacion externa con perdida de definicion en el borde alfa.
- Reproducibilidad parcial: la model card indica que la inferencia de imagen unica en BF16 puede diferir ligeramente del lote de referencia de 16 prompts, por lo que los resultados no son bit-exactos.
- Licencia no disponible: la model card no declara licencia del modelo; remite a LICENSE.md con terminos de componentes y proveedores. Antes de uso comercial hay que verificar la licencia del adaptador y de los pesos base (RAEv2 T2I K7, Qwen3-0.6B y el decodificador AlphaRAE), que pueden tener condiciones distintas.
- Datos de entrenamiento limitados: entrenado sobre 16.344 capas con subtitulados; no se documenta la composicion del dataset, lo que limita la evaluacion de sesgos y cobertura de dominios.
- Riesgo de alucinacion de contenido: como todo modelo generativo de difusion, puede producir objetos, texturas o geometrias plausibles pero incorrectas; no hay metricas de fidelidad publicadas.
- Sesgos: no se documentan analisis de sesgo; el conjunto es pequeno y con subtitulado en ingles, lo que probablemente sesga hacia conceptos y estilos presentes en el corpus.
- Coste de puesta en marcha: la primera ejecucion requiere descargar unos 14,3 GB y clonar el repositorio de codigo; no hay version empaquetada en bibliotecas de inferencia estandar.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte comunitario y el mantenimiento no pueden considerarse contrastados.
- Advertencia de uso: el modelo requiere ejecutar codigo desde el repositorio de GitHub del autor; conviene revisar el codigo antes de ejecutarlo en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TonyZhan/AlphaRAE-Text-to-RGBA
- Repositorio de codigo: https://github.com/TonyZhan10/AlphaRAE
- Modelo base: https://huggingface.co/quandao10/raev2-t2i-flux2syn2m-dinov3l-k7
- Decodificador AlphaRAE K7 General 256: https://huggingface.co/TonyZhan/AlphaRAE-Reconstruction
- Variante condicionada por clases: https://huggingface.co/TonyZhan/AlphaRAE-ImageNet
- Codificador de texto Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Adaptador (safetensors): https://huggingface.co/TonyZhan/AlphaRAE-Text-to-RGBA/blob/main/k7-general-dora.safetensors
- Manifiesto de configuracion: https://huggingface.co/TonyZhan/AlphaRAE-Text-to-RGBA/blob/main/manifest.json
- Terminos de licencia y componentes: https://huggingface.co/TonyZhan/AlphaRAE-Text-to-RGBA/blob/main/LICENSE.md
