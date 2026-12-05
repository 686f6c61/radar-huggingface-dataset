# softandsweet/julia-2-bf16-long32k-rngd-fxbx

## Resumen

Julia-2 es un modelo de decisión (decision model) desarrollado originalmente por SupersonicLabs bajo licencia Apache-2.0 y empaquetado en este repositorio por el usuario softandsweet para su ejecución sobre aceleradores NPU Furiosa RNGD mediante el runtime fxbX. No es un modelo generativo de texto al uso: su función es calcular probabilidades de opción para preguntas tipadas (choice), devolviendo una distribución sobre alternativas definidas por el usuario en formato texto/JSON. El checkpoint original se encuentra en estado DRAFT según la model card.

El paquete incluye código Python ejecutable: las fuentes del runtime FHA (compiler_engine, fijadas por SHA256) y el adaptador de Julia-2. Soporta prompts de hasta 32768 tokens verificados; las entradas que superan ese límite se rechazan en lugar de truncarse, y el rango 32769-262144 no está verificado. La cabeza de lectura (readout head) se ha convertido a bf16 desde el fp32 original.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue específico para hardware NPU Furiosa RNGD, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. Es útil como referencia para quienes evalúen portar modelos de decisión a aceleradores especializados, pero no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión con cabeza de lectura sobre opciones tipadas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32768 tokens verificados (entradas mayores se rechazan; 32769-262144 no verificado) |
| Tipos de cuantización | BF16 (cabeza de lectura convertida de fp32 a bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo original y paquete) |
| Formato de pesos | .fxbx (artefacto empaquetado para fxbX); checkpoint original en SupersonicLabs/Julia-2 |
| Tamaño del repositorio | 1.5 GB |
| Runtime requerido | fxbX 0.10.9; SDK 2026.4.0 |
| Hardware objetivo | Furiosa RNGD (NPU) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original (tipo de transformer, número de capas, dimensión oculta ni composición del dataset de entrenamiento). Lo que sí se especifica es su naturaleza funcional: un modelo de decisión que, dado un estado (state) y un conjunto de preguntas tipadas con criterios e instrucciones, emite probabilidades sobre las opciones disponibles. El ejemplo de la model card ilustra el contrato: un ticket de soporte con criterios "billing" y "tech" y la instrucción de asignar equipo.

El port a RNGD introduce particularidades técnicas relevantes para el rendimiento: los tokens iniciales se procesan en bloques de 64 tokens, mientras que los tokens restantes y cada sufijo de pregunta se procesan token a token a aproximadamente 85 ms por token, con hasta unos 5 segundos adicionales por consulta. La primera carga tarda aproximadamente 3,6 minutos debido a la reproducción del grafo del SDK y el calentamiento. No se documentan detalles sobre RLHF, DPO ni innovaciones de atención.

## Capacidades

- Cálculo de probabilidades de opción para preguntas tipadas (tipo choice) en formato texto/JSON.
- Procesamiento de estado estructurado (state) junto con preguntas y criterios definidos por el usuario.
- Soporte de prompts largos de hasta 32768 tokens verificados, con rechazo explícito de entradas superiores.
- Ejecución en hardware NPU Furiosa RNGD mediante el runtime fxbX.
- Modo de validación estática e inspección del artefacto mediante `fxbx inspect` y `fxbx validate`.
- No soporta imagen, audio ni entrada en vivo (solo ruta texto/JSON).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y un conjunto de criterios (facturación, técnico) para devolver la probabilidad de asignación a cada equipo, tal como muestra el ejemplo oficial de la model card.
- Clasificación de intención en pipelines de atención al cliente: con prompts de hasta 32768 tokens, puede incorporar historial de conversación extenso como estado y emitir probabilidades sobre intenciones predefinidas.
- Triaje documental en entornos regulados: al devolver distribuciones de probabilidad en lugar de texto libre, facilita la auditoría de decisiones y el establecimiento de umbrales de confianza.
- Evaluación de portabilidad a NPU: sirve como banco de pruebas para medir latencia (85 ms/token) y coste de carga (3,6 min) de modelos de decisión en Furiosa RNGD frente a alternativas en GPU.
- Moderación de contenido con categorías tipadas: definir criterios de aceptación/rechazo y obtener probabilidades por categoría para umbrales configurables.
- Experimentación con modelos de decisión en investigación: el contrato JSON de entrada/salida permite integrar el modelo en pipelines de evaluación sin generar texto libre, reduciendo el riesgo de alucinación en la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento documentados son operativos: aproximadamente 85 ms por token en la fase token a token, bloques de 64 tokens en la fase inicial, hasta 5 segundos adicionales por consulta y 3,6 minutos de primera carga.

## Requisitos de hardware

- Hardware objetivo: host Furiosa RNGD con driver, SDK (2026.4.0) y dependencias Python compatibles.
- VRAM estimada: no disponible (no es una GPU convencional; el artefacto pesa 1,5 GB en el repositorio).
- GPU recomendadas: no aplica; el paquete está compilado para NPU Furiosa RNGD.
- ¿Cabe en GPU de consumo? No disponible; el artefacto .fxbx está empaquetado para el runtime fxbX y no se documenta una ruta de ejecución en GPU de consumo.
- Opciones de despliegue: `fxbx run`, `fxbx predict` (entradas JSON con nombre para modelos no conversacionales) y `fxbx serve` (HTTP no verificado según la model card).
- Latencia y throughput: aproximadamente 85 ms por token en la fase secuencial; primera carga de unos 3,6 minutos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con salida de probabilidades sobre opciones tipadas) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint original está en estado DRAFT según la model card; no debe asumirse estabilidad de comportamiento en producción.
- El paquete incluye código Python ejecutable (runtime FHA y adaptador); solo debe instalarse desde editores de confianza.
- La validación estática y la publicación no constituyen una aceptación de inferencia en NPU; debe consultarse la evidencia de validación del release.
- El servido HTTP (`fxbx serve`) no está verificado.
- Los prompts de más de 32768 tokens se rechazan, no se truncan; el rango 32769-262144 no está verificado.
- Solo ruta texto/JSON: sin imagen, audio ni entrada en vivo.
- No se especifican idiomas soportados, sesgos conocidos ni comportamiento frente a entradas ambiguas.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse todas las licencias incluidas en el paquete.
- Cero descargas y cero likes en el momento de la consulta; ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softandsweet/julia-2-bf16-long32k-rngd-fxbx
- Modelo original: SupersonicLabs/Julia-2 (commit b3e610b47d140cc4fcbd00d7b58b86184a13bcff)
- Runtime fxbX: https://github.com/smallstep-zzz/fxbX
