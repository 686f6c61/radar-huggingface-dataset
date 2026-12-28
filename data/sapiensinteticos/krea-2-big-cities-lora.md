# Sapiensinteticos/Krea-2-Big-Cities-LoRA

## Resumen

Krea 2 Big Cities LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes texto-a-imagen, publicado por Sapiensinteticos y pensado para el modelo base krea/Krea-2-Turbo. Su proposito es concreto: transformar descripciones urbanas convencionales en escenas de arquitectura colosal, con edificios que se elevan hasta las nubes, perspectiva amplia y gran profundidad atmosferica. Se activa mediante la palabra disparadora `bgctysint`.

El adaptador se distribuye en dos ficheros safetensors, uno de 162 MB para Z-Image Turbo y otro de 218 MB para Krea 2, con un repositorio total de 0,4 GB. La recomendacion del autor es usarlo con fuerza 1.3, 10 pasos, CFG 1, sampler euler/simple y resolucion 1344 x 768 sobre Krea 2 Turbo.

Su relevancia practica radica en que especializa un modelo turbo ya rapido en un estilo muy diferenciado (paisajes urbanos monumentales de fantasia) sin necesidad de reentrenar el modelo base, y con opciones de despliegue tanto local (ComfyUI, diffusers) como mediante API de pago por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen; modelo base krea/Krea-2-Turbo |
| Parametros totales | No disponible (adaptador de 162 MB para Z-Image Turbo y 218 MB para Krea 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors, precision no especificada en la informacion) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos proporcionados) |
| Licencia | sint-fyi-model-license (etiqueta `license: other`, con enlace a LICENSE.md en el repo) |
| Formato de pesos | safetensors (`krea-2-big-cities_zit-1-0.safetensors`, `krea-2-big-cities_krea-1-0.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base de difusion krea/Krea-2-Turbo (y tambien compatible con Z-Image Turbo, segun los ficheros publicados). No se ha publicado informacion sobre el numero de pasos de entrenamiento, el dataset utilizado ni la composicion de las imagenes de entrenamiento.

La model card documenta el procedimiento de inferencia recomendado: palabra disparadora `bgctysint` al inicio del prompt, fuerza 1.3 (a 1.0 funciona con menos niebla y menos profundidad), 10 pasos de muestreo, CFG 1, sampler euler con programador simple y resolucion 1344 x 768. El autor indica ademas que el LoRA responde mejor a vistas amplias y a descripciones de arquitectura por tradicion (templos de arenisca, agujas goticas, pagodas, iglesias barrocas) en lugar de nombres de monumentos concretos, que el modelo tiende a reproducir a escala real como si fueran postales.

## Capacidades

- Generacion de imagenes texto-a-imagen de ciudades y paisajes urbanos con escala monumental (arquitectura que se eleva hasta las nubes).
- Especializacion estilistica: profundidad atmosferica apilada, luz calida, multitudes representadas como grano, vistas aereas y panoramicas amplias.
- Coherencia con el modelo base: hereda las capacidades de Krea 2 Turbo (y Z-Image Turbo) al aplicarse como adaptador.
- Compatibilidad con ComfyUI (carpeta `models/loras`) y con la libreria diffusers.
- Uso como API gestionada (modelo `krea-2-big-cities` en la API de Sapiens Sinteticos, con pago por imagen y pago por llamada en USDC mediante x402).
- No se han documentado capacidades de vision, audio, tool calling ni agentes, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Generacion de fondos para videojuegos y animacion: el LoRA produce paisajes urbanos monumentales con perspectiva amplia, adecuados como arte de fondo o concept art de mundos de fantasia.
- Ilustracion editorial y de libros: escenas de ciudades imaginarias para portadas y capitulos, usando la receta de 10 pasos, CFG 1 y 1344 x 768 para iterar rapido durante la exploracion visual.
- Concept art para produccion audiovisual: vistas aereas o de gran angulo de arquitectura colosal, que el autor documenta como el modo en que el adaptador rinde mejor.
- Generacion via API sin GPU: entornos donde no se dispone de GPU pero se quiere este estilo concreto, usando el endpoint gestionado a 0,05 USD por imagen (con la palabra disparadora aplicada automaticamente).
- Integracion en pipelines de ComfyUI: colocando el safetensors en `models/loras` y cargandolo sobre Krea 2 Turbo o Z-Image Turbo para flujos de trabajo por lotes.
- Creacion de escenarios fantasia con mezcla de elementos historicos y modernos (tranvias, torres de vidrio, ferris) a peticion del prompt, un caso que los ejemplos de la model card cubren de forma explicita.
- Prototipado rapido de ideas visuales para arte conceptual, aprovechando el bajo coste por imagen y la generacion en 10 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no proporciona metricas cuantitativas (FID, CLIP score, comparativas) en la model card facilitada; unicamente ejemplos cualitativos con prompt, semilla y peso en la galeria del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Dependera del modelo base (Krea 2 Turbo o Z-Image Turbo) y de la resolucion (1344 x 768 recomendada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el modelo puede ejecutarse sin GPU local a traves de AItag Connect o de la API de Sapiens Sinteticos (0,05 USD por imagen).
- Opciones de despliegue: ComfyUI (copiar el fichero a `models/loras` y cargarlo sobre Z-Image Turbo o Krea 2), libreria `diffusers`, y API gestionada de Sapiens Sinteticos (tambien con pago por llamada via x402 en Base).
- Latencia y throughput estimados: no disponibles; la receta recomendada (10 pasos, CFG 1, euler/simple) es de tipo turbo, orientada a generacion rapida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Big Cities LoRA (Sapiensinteticos) | LoRA sobre Krea 2 Turbo / Z-Image Turbo | 162-218 MB (adaptador) | No aplica; resolucion recomendada 1344 x 768 | sint-fyi-model-license | Hugging Face, ComfyUI, API Sapiens Sinteticos, Civitai |
| Krea-2-Turbo (krea) | Modelo base texto-a-imagen | No disponible | No disponible | No disponible en esta ficha | Modelo base referenciado en Hugging Face |
| Z-Image Turbo | Modelo base texto-a-imagen | No disponible | No disponible | No disponible | Compatible segun fichero publicado |

No se dispone de datos de rendimiento comparativo entre este LoRA y otros adaptadores de estilo ciudadano; no se han publicado metricas en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte que nombrar un monumento famoso por su nombre devuelve una imagen tipo postal a escala real, no colosal; hay que describir la arquitectura por tradicion, no el landmark.
- Las vistas interiores y a nivel de calle reducen la escala: "una lonja de mercado sigue siendo una lonja de mercado".
- A fuerza 1.0 el efecto de escala existe pero con menos niebla y menos profundidad; la fuerza recomendada es 1.3.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre el rendimiento del adaptador con prompts en castellano.
- Al ser un LoRA de estilo, hereda los sesgos del modelo base (Krea 2 Turbo), cuyos sesgos concretos no se detallan en la informacion disponible.
- Riesgo de alucinacion visual: el modelo improvisa detalles arquitectonicos y de entorno, por lo que no debe usarse para representar lugares reales con fidelidad.
- La licencia es `sint-fyi-model-license` (etiqueta `license: other`); las condiciones de uso comercial no estan detalladas en la informacion disponible y remiten al fichero LICENSE.md del repositorio.
- El despliegue local requiere el modelo base compatible y su VRAM asociada, dato que no se publica en esta ficha.
- El pago por imagen en la API tiene un coste de 0,05 USD y un credito de prueba de 1 USD para cuentas nuevas, segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Big-Cities-LoRA
- Pagina de la licencia: LICENSE.md (en el propio repositorio de Hugging Face)
- Demo en navegador (AItag Connect): https://www.aitag.app/connect/krea-2-big-cities
- Pagina en Civitai: https://civitai.com/models/3053843
- API de Sapiens Sinteticos (tarifas): https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-big-cities
- Modelo base: krea/Krea-2-Turbo (referenciado en la model card)
