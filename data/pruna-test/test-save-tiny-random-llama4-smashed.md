# pruna-test/test-save-tiny-random-llama4-smashed

## Resumen

`pruna-test/test-save-tiny-random-llama4-smashed` es un artefacto de prueba publicado por el equipo de Pruna AI bajo el namespace `pruna-test`. No es un modelo entrenado para uso real: se trata de un modelo aleatorio de tipo "tiny" derivado de la arquitectura Llama 4 (etiqueta `llama4_text`), empaquetado con la librería Pruna para verificar el flujo de guardado y carga de modelos optimizados. Su tamaño es de apenas 6.519.792 parámetros, lo que lo sitúa en el orden de un modelo de juguete destinado a tests de integración.

El interés del repositorio es exclusivamente técnico y de infraestructura: sirve como ejemplo reproducible de cómo Pruna serializa un modelo junto con su configuración de compresión (`smash_config.json`). Dicha configuración, en este caso, tiene todas las técnicas de optimización desactivadas (AWQ, GPTQ, HQQ, torch.compile, cuantización int8, etc.), lo que confirma que el artefacto no incorpora ninguna compresión efectiva.

Por tanto, esta ficha debe leerse como documentación de un fixture de pruebas y no como la de un modelo desplegable. Cualquier evaluación de capacidades, benchmarks o calidad de generación carece de sentido aquí, ya que los pesos son aleatorios y el modelo no ha sido entrenado con datos reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 4 (variante texto, `llama4_text`); modelo "tiny" de prueba |
| Parametros totales | 6.519.792 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el `smash_config.json` muestra todas las técnicas de cuantización desactivadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta como `llama4_text`, lo que indica que sigue la arquitectura de la familia Llama 4 en su variante de texto, pero en una escala reducida ("tiny") pensada para pruebas. No se dispone de información sobre número de capas, dimensión oculta, cabezas de atención ni configuración de atención (por ejemplo, si emplea atención lineal o decodificación especulativa), más allá de lo que pueda inferirse de la arquitectura base Llama 4.

No hay evidencia de entrenamiento con datos reales: el sufijo `tiny-random` del identificador y el origen del repositorio (`pruna-test`) apuntan a pesos inicializados aleatoriamente. No se documenta número de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. La única "innovación" técnica asociada es el propio pipeline de Pruna: el modelo se guarda con un `smash_config.json` que describe qué optimizaciones se aplicaron; en este caso, ninguna.

## Capacidades

- Generación de texto: únicamente a nivel de interfaz, mediante `transformers` o `PrunaModel`. Al ser pesos aleatorios, la salida no es coherente.
- Carga optimizada con Pruna: permite verificar el ciclo `PrunaModel.from_pretrained(...)` y la aplicación de configuraciones de compresión.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede desplegarse en infraestructura de Hugging Face Endpoints para pruebas de integración.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Test de integración de Pruna: validar que el flujo de guardado y recarga de un modelo comprimido funciona de extremo a extremo en CI, usando un modelo de 6,5 M de parámetros que se ejecuta en CPU en milisegundos.
- Pruebas de regresión del serializador: comprobar que `smash_config.json` se genera, se lee y se reaplica correctamente tras cambios en la librería.
- Desarrollo de pipelines de despliegue: ensayar el empaquetado y la carga en Hugging Face Endpoints sin coste de GPU ni tiempos de descarga elevados.
- Validación de compatibilidad con `transformers`: verificar que la clase `llama4_text` carga correctamente pesos safetensors de un modelo diminuto.
- Docencia y demos de optimización: mostrar el esquema de configuración de Pruna sin necesidad de descargar un modelo de gran tamaño.
- Pruebas de humo en entornos con recursos limitados: ejecutar inferencias en CPU (`device: "cpu"` en la configuración) para validar instalaciones y dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un modelo de pesos aleatorios, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) sería irrelevante.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (6,5 M de parámetros); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; la configuración del modelo especifica `device: "cpu"`.
- GPU consumer: cabe en cualquier tarjeta, incluidas iGPU y sistemas embebidos.
- Opciones de despliegue: `transformers` y `PrunaModel` (carga vía `load_fns: ["transformers"]`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo diminuto en CPU, la latencia esperada es de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|
| `pruna-test/test-save-tiny-random-llama4-smashed` | 6,5 M | no disponible | no disponible | Fixture de pruebas de Pruna |
| `hf-internal-testing/tiny-random-llama4` | no disponible en la información | no disponible | no disponible | Modelo base de pruebas de Hugging Face del que deriva |
| Modelos Llama 4 reales (p. ej. Scout, Maverick) | cientos de miles de millones | no disponible en la información | licencia comunitaria Llama | Modelos de producción |

La comparación con modelos de producción no es significativa: este artefacto solo es comparable con otros modelos "tiny-random" usados en tests de CI.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no genera texto coherente ni responde a instrucciones; no debe usarse en producción ni en demos de cara al público.
- Sin licencia declarada: no hay términos de uso, lo que impide determinar si el uso comercial está permitido.
- Sin idiomas declarados: no se puede asumir soporte multilingüe.
- Configuración de compresión vacía: todas las optimizaciones de Pruna están desactivadas, por lo que no sirve para medir ganancias de rendimiento reales.
- Riesgo de confusión: el nombre incluye "llama4", lo que puede llevar a error si se busca un modelo Llama 4 funcional.
- Sin garantías de mantenimiento: al estar en un namespace de pruebas (`pruna-test`), el repositorio puede cambiar o eliminarse sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pruna-test/test-save-tiny-random-llama4-smashed
- Modelo base de pruebas: https://huggingface.co/hf-internal-testing/tiny-random-llama4
- Repositorio de Pruna: https://github.com/PrunaAI/pruna
- Documentación de Pruna: https://docs.pruna.ai/en/stable/
- Twitter de Pruna AI: https://twitter.com/PrunaAI
- LinkedIn de Pruna AI: https://www.linkedin.com/company/93832878/
- Discord de Pruna AI: https://discord.gg/JFQmtFKCjd
- Reddit de Pruna AI: https://www.reddit.com/r/PrunaAI/
