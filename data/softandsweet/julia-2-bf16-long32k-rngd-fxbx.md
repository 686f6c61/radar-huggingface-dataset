# softandsweet/julia-2-bf16-long32k-rngd-fxbx

## Resumen

Julia-2 es un modelo de decisión de SupersonicLabs, distribuido en este repositorio como un paquete portado al acelerador Furiosa RNGD mediante el runtime fxbX. No es un modelo generativo de chat al uso: su propósito es responder preguntas tipadas devolviendo probabilidades sobre opciones, a partir de una entrada en texto o JSON. El checkpoint original se encuentra en estado DRAFT y esta publicación es una conversión de terceros (autor softandsweet) que empaqueta kernels compilados y código Python ejecutable del adaptador.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue muy específico: un modelo de decisión en BF16 con prompts verificados de hasta 32.768 tokens, con rechazo explícito (no truncado) de entradas más largas. El repositorio ocupa 1,5 GB y se publica bajo licencia Apache-2.0, pero su uso está condicionado a hardware Furiosa RNGD, al SDK 2026.4.0 y al runtime fxbx 0.10.10 o superior para servido HTTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión texto/JSON; no se detalla la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens verificados (32769–262144 no verificados; rechazo sin truncado) |
| Tipos de cuantización | BF16 (cabezal de lectura en bf16; el original en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (origen y paquete) |
| Formato de pesos | paquete .fxbx (release long32k-0.1) con SHA256 fijado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, MoE u otra familia, ni el número de parámetros. Lo que sí se documenta es la naturaleza funcional del modelo: un "decision model" que, dada una pregunta tipada (por ejemplo, de tipo `choice` con criterios y opciones) y un estado textual, devuelve probabilidades sobre las opciones. La ruta soportada es exclusivamente texto/JSON, sin imagen, audio ni entrada en directo.

El entrenamiento no está documentado en la model card: no hay datos sobre número de tokens, composición del dataset ni si se aplicó RLHF o DPO. La única innovación técnica destacable es la del port a RNGD con fxbX: los tokens iniciales se procesan en bloques de 64 tokens y el resto, junto con cada sufijo de pregunta, se procesa token a token (aproximadamente 85 ms por token, con hasta unos 5 s adicionales). El cabezal de lectura se rebajó de fp32 a bf16 respecto al original.

## Capacidades

- Decisión sobre preguntas tipadas: devuelve probabilidades por opción para preguntas de tipo `choice` con criterios definidos.
- Procesamiento de entradas en texto y JSON estructurado.
- Ventana de contexto larga: prompts de hasta 32.768 tokens verificados, con rechazo explícito de entradas mayores en lugar de truncarlas.
- Servido HTTP mediante `fxbx serve` (requiere fxbx 0.10.10 o superior), con endpoint `/predict` que acepta JSON con `questions` y `state`.
- Ejecución local mediante `fxbx run Julia-2 --sample` y `fxbx predict` para entradas JSON con nombre.
- Sin soporte de visión, audio ni entrada en directo.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card muestra una pregunta `choice` con criterios "billing" y "tech" sobre un estado con el texto del ticket; el modelo devuelve probabilidades para asignar el equipo adecuado, lo que permite umbralizar la decisión o escalar a revisión humana cuando la confianza es baja.
- Clasificación de documentos largos: con 32.768 tokens de contexto verificado, puede decidir sobre contratos, informes o hilos de correo extensos sin fragmentarlos, evitando la pérdida de información que introduce el truncado.
- Triage en pipelines de atención al cliente: integrado vía HTTP en un servicio interno que envía `questions` y `state` en JSON y consume las probabilidades para priorizar o derivar casos.
- Validación de formularios y solicitudes: preguntas tipadas con criterios explícitos permiten decidir si una solicitud cumple requisitos, devolviendo distribución de probabilidad en lugar de una respuesta binaria opaca.
- Sistemas de decisión con umbral configurable: al recibir probabilidades, el sistema aguas abajo puede fijar umbrales de aceptación, rechazo o revisión manual según el coste del error en cada caso.
- Evaluación de políticas o reglas sobre texto: usar el modelo como componente de decisión en flujos donde se compara el estado textual frente a criterios definidos por el operador.
- Procesamiento por lotes en hardware RNGD: para volúmenes altos de decisiones repetitivas en un entorno con aceleradores Furiosa, aprovechando el servido HTTP con timeouts amplios (el ejemplo usa 600 s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento documentados son operativos: primera carga de aproximadamente 3,6 minutos (replay de grafo del SDK y warm-up), unos 85 ms por token en la fase token a token, y una petición de 32.542 tokens servida en aproximadamente 47 s. Las peticiones de más de 32.768 tokens se rechazan con HTTP 400 sin truncado.

## Requisitos de hardware

- Hardware obligatorio: host Furiosa RNGD con driver, SDK (2026.4.0) y dependencias Python compatibles. No se documenta ejecución en GPU convencional.
- VRAM estimada para inferencia: no disponible (el despliegue es sobre NPU RNGD, no GPU).
- GPU recomendadas: no aplica; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el paquete está atado a RNGD.
- Opciones de despliegue: runtime fxbX (`fxbx run`, `fxbx serve`, `fxbx predict`, `fxbx inspect`, `fxbx validate`), con fxbx 0.10.10 o superior para servido HTTP; fxbx 0.10.9 y anteriores limitan el cuerpo de la petición a 64 KiB (unos 14.000 tokens).
- Latencia y throughput: aproximadamente 85 ms por token en la fase token a token; primera carga de unos 3,6 minutos; petición de 32.542 tokens en unos 47 s vía HTTP.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con salida de probabilidades sobre opciones) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint en estado DRAFT: el propio autor del modelo original lo etiqueta como borrador, lo que desaconseja su uso en producción sin validación adicional.
- Port de terceros: el paquete incluye código Python ejecutable (fuentes del runtime FHA, `compiler_engine` fijado por SHA256, y el adaptador de Julia-2); la model card advierte explícitamente de usar solo publicadores de confianza.
- La validación estática y la publicación no equivalen a aceptación de inferencia en NPU; hay que consultar la evidencia de validación del release.
- Sin verificación de inferencia en NPU según la propia model card ("Not NPU inference verification").
- Contexto limitado a 32.768 tokens verificados; el rango 32769–262144 no está verificado y las entradas mayores se rechazan con error en lugar de truncarse, lo que exige gestionar ese caso en el cliente.
- fxbx 0.10.9 y anteriores truncan de facto el cuerpo de la petición a 64 KiB (unos 14.000 tokens), por lo que es imprescindible actualizar a 0.10.10 o superior.
- Solo ruta texto/JSON: sin visión, audio ni entrada en directo.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez.
- Licencia Apache-2.0 en origen y paquete, pero la model card insta a revisar todas las licencias incluidas en el paquete.
- Dependencia fuerte de un stack propietario (Furiosa RNGD, SDK 2026.4.0, fxbX), lo que limita la portabilidad y añade riesgo de versión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softandsweet/julia-2-bf16-long32k-rngd-fxbx
- Modelo original: SupersonicLabs/Julia-2 (commit b3e610b47d140cc4fcbd00d7b58b86184a13bcff)
- Runtime fxbX: https://github.com/smallstep-zzz/fxbX
