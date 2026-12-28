# teoto4/Fan-Fwzholic-MOSS-Author-02

## Resumen
Fan-Fwzholic-MOSS-Author-02 es un LoRA experimental de la comunidad, publicado por el usuario teoto4, para colorear paginas de manga en escala de grises mediante un pipeline de image-to-image construido sobre MOSS-Image Base y sobre el adaptador MOSS-MangaColorist-v1 de moonrailgun. Su objetivo declarado es preservar los contornos dibujados mientras se anaden capas de color, y se presenta como un experimento no oficial sin afiliacion con el artista original; el nombre hace referencia a una coleccion impresa.

El adaptador no es un modelo autonomo: contiene unicamente la actualizacion de bajo rango que se aplica despues de cargar el backbone de difusion y el adaptador previo de coloreado de manga. El backbone congelado tiene 5.082.308.608 parametros y el LoRA anade 5.013.504 parametros entrenables con rango 8 sobre las proyecciones QKV y de salida de atencion fusionadas en los bloques 8 a 41 del transformer de difusion.

Es relevante ahora como ejemplo de adaptacion encadenada de LoRA en pipelines de difusion para un dominio muy especifico, pero sus propios autores advierten de un conjunto de entrenamiento muy pequeno (17 laminas a color, 85 ventanas nativas de entrenamiento), validacion limitada y ausencia total de benchmarks frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre backbone de difusion MOSS-Image Base; proyecciones QKV y de salida de atencion fusionadas en bloques 8-41 |
| Parametros totales | 5.013.504 parametros entrenables en el adaptador; backbone congelado de 5.082.308.608 parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16 para el backbone segun los pesos proporcionados por Comfy-Org; el LoRA se distribuye en safetensors (precision no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; se indica que los modelos base (MOSS-Image Base y MangaColorist v1) se distribuyen aparte bajo Apache 2.0, y no se conceden derechos sobre el manga ni los personajes originales |
| Formato de pesos | safetensors (`Fan-Fwzholic-MOSS-Author-02.safetensors`) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA (rank 8, scale 1) dirigido a las proyecciones QKV y de salida de las capas de atencion fusionadas de los bloques 8 a 41 del transformer de difusion de MOSS-Image Base. El entrenamiento se realizo continuando un adaptador anterior (paso 68) y se guardo en el paso 43 de la segunda ejecucion con semilla 28973, tasa de aprendizaje 0.000052 y peso auxiliar de color 0.13. El entrenamiento local se ejecuto con PyTorch 2.12.1+cu130.

Los datos de entrenamiento son 17 laminas a color de las que se extrajeron 85 ventanas nativas, incluyendo variantes en escala de grises y variantes con guia de materiales. No se emplearon parches en el codificador de texto; si se aplicaron los 252 parches de MangaColorist y 68 parches personales del modelo. El autor indica que el adaptador se aplica sobre el backbone congelado y sobre MangaColorist v1 cargado a fuerza 1.0, con loaders de LoRA de tipo model-only.

## Capacidades
- Colorizacion de paginas de manga en escala de grises: transforma imagenes en escala de grises en versiones a color preservando los contornos originales.
- Pipeline image-to-image con difusion: se usa junto con MOSS-Image Base y MOSS-MangaColorist-v1, no de forma aislada.
- Encadenamiento de LoRA: compatible con el adaptador previo de colorizacion de manga cargado antes con fuerza 1.0.
- Preservacion de trazado: el objetivo declarado es mantener los contornos del dibujo original al anadir color.
- Sin capacidades de texto, codigo, matematicas, tool calling, agentes, vision analitica ni audio.
- Parametros de inferencia sugeridos: prompt `comic`, 30 pasos, CFG 3, semilla 7 y sampler `er_sde`.
- No incluye funcionalidad de pistas de material independientes, coincidencia de vestuario entre paginas, recuperacion de luz, proteccion de rotulacion ni paleta de impresion; el autor aclara que estas funciones pertenecen a una aplicacion externa y no estan en los pesos.

## Casos de uso
- Colorizacion de paginas de manga proyectos propios: usar una pagina escaneada en escala de grises como entrada y aplicar la cadena MOSS-Image Base + MangaColorist v1 + este LoRA para obtener una version coloreada compatible con el estilo del conjunto de entrenamiento.
- Prototipado de color en flujos ComfyUI: integrar el LoRA en un grafo de image-to-image junto con los dos adaptadores previos para probar variaciones rapidas de color manteniendo fijos los parametros del pipeline (pasos, CFG, sampler).
- Estudios estilisticos comparativos: alternar la activacion del segundo LoRA con el resto de parametros fijos para medir visualmente el impacto del adaptador antes de decidir si se incorpora a un pipeline de produccion.
- Experimentos academicos sobre encadenado de LoRA: usar este repositorio como referencia de un caso real de adaptador de bajo rango entrenado sobre otro adaptador ya entrenado (MangaColorist v1) para investigar el efecto de apilar LoRA en modelos de difusion.
- Aplicaciones educativas de colorizacion de ilustraciones: dado que no contiene las imagenes originales ni anotaciones de usuario, se puede usar como ejemplo de adaptacion especifica de dominio con un conjunto de datos muy reducido.
- Prototipado artistico con supervision humana: el autor indica que no reproduce una pagina acabada por si solo, por lo que el uso realista es como pieza de un flujo en el que un artista o disenador revisa y corrige el resultado; no se recomienda como sustituto directo de un pipeline completo.
- Evaluacion de robustez de LoRA apilados: util como caso de prueba para medir efectos colaterales sobre contornos y color cuando se combinan varios adaptadores de manga en un pipeline de difusion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no se reclama superioridad frente a alternativas, la validacion es pequena y no hay estimacion independiente de generalizacion a otros artistas.

## Requisitos de hardware
- El repositorio tiene un tamano de 0.0 GB y contiene unicamente el LoRA (5.013.504 parametros entrenables), por lo que su huella en memoria es muy reducida.
- La VRAM necesaria viene determinada por el backbone MOSS-Image Base (5.082.308.608 parametros) cargado en BF16 junto con MOSS-MangaColorist v1; el autor no proporciona cifras concretas de VRAM.
- El autor no especifica GPU recomendadas ni si el pipeline cabe en tarjetas consumer. No hay datos publicados de latencia ni throughput.
- Despliegue comprobado por el autor: ComfyUI con loaders de LoRA de tipo model-only (fuerza 1.0 para MangaColorist v1 y para este adaptador). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores, al no ser un modelo de lenguaje.
- Ajustes sugeridos de inferencia: 30 pasos, CFG 3, semilla 7 y sampler `er_sde`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparable |
|---|---|---|---|---|---|---|
| Fan-Fwzholic-MOSS-Author-02 | LoRA de colorizacion sobre MOSS-Image Base | 5.013.504 entrenables (backbone 5.082.308.608) | no disponible | no disponible en el repo; bases Apache 2.0 | HF, 0 descargas y 0 likes en la ficha | sin benchmarks |
| MOSS-MangaColorist-v1 (moonrailgun) | Adaptador previo de colorizacion de manga sobre MOSS-Image Base | no disponible | no disponible | Apache 2.0 segun el autor del LoRA | HF | no disponible |
| MOSS-Image Base (OpenMOSS-Team) | Backbone de difusion de imagen | 5.082.308.608 | no disponible | Apache 2.0 segun el autor del LoRA | HF | no disponible |

## Limitaciones y advertencias
- Es un experimento no oficial de la comunidad, sin afiliacion con el artista original ni con el equipo de MOSS.
- Conjunto de entrenamiento muy pequeno: 17 laminas a color y 85 ventanas nativas; validacion reducida y sin estimacion independiente de generalizacion a otros artistas.
- Un control de validacion incluido originalmente contenia un panel solapado y fue excluido.
- El autor advierte de que la coincidencia de sujetos y algunos tonos de vestuario siguen siendo poco fiables.
- El archivo contiene unicamente el adaptador LoRA; no reproduce una pagina acabada por si solo y no incluye imagenes de ejemplo ni anotaciones de usuario.
- No incorpora las funciones de pista de material, coincidencia de vestuario entre paginas, recuperacion de luz, proteccion de rotulacion ni paleta de impresion; esas funciones viven en una aplicacion externa.
- Etiquetado como `not-for-all-audiences`: el conjunto de entrenamiento incluye ilustraciones para adultos. El autor prohibe explicito el uso para representaciones sexualizadas de menores, explotacion o imagenes no consentidas, y pide usar solo arte autorizado.
- Licencia del repositorio no disponible en la ficha de Hugging Face; los modelos base se distribuyen bajo Apache 2.0, pero no se conceden derechos sobre el manga ni sobre los personajes originales.
- No hay benchmarks publicados ni evidencia cuantitativa de superioridad frente a alternativas.
- No se proporcionan datos de cuantizacion, idiomas ni requisitos de hardware especificos, lo que impide garantizar un despliegue reproducible fuera del entorno ComfyUI del autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/teoto4/Fan-Fwzholic-MOSS-Author-02
- Modelo base MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Adaptador MOSS-MangaColorist-v1: https://huggingface.co/moonrailgun/MOSS-MangaColorist-v1

Hashes SHA-256 proporcionados por el autor:
- Base diffusion model: `cacd158728a1fb9e57c408a922b54752ec71fceb566b3821269927964e62b41f`
- MangaColorist: `610cf383d4d35a71200dae848e0a6ebfa554f7405ead59bc72cac8cc41c12082`
- Fan-Fwzholic-MOSS-Author-02.safetensors: `e4e924a933472f9aae1a3f27fc8d44c226f17315482fd827468182fc1cfce8b2`
