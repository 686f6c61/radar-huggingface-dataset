# philipjohnbasile/Wisp-2.1-1.5B-Pro

## Resumen
Wisp-2.1-1.5B-Pro es un modelo de generacion de codigo especializado en autocompletado en editor, desarrollado por philipjohnbasile como parte de la familia Wisp. Se construye como un fine-tune del modelo base Qwen/Qwen2.5-Coder-1.5B, orientado especificamente a tareas de fill-in-the-middle (FIM), es decir, completar codigo en el punto del cursor dentro de un contexto de repositorio. Con 1.543.714.304 parametros, esta pensado para ejecutarse en local, incluyendo equipos Apple Silicon mediante una edicion MLX separada con decodificacion especulativa EAGLE-3.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como especializado en codigo, con capacidades conversacionales segun los tags de la model card. Su propuesta de valor es ofrecer latencia baja (30,4 ms por pulsacion en caliente con MLX) y una ventana de contexto suficiente para completar codigo con conciencia del repositorio, en un tamano que cabe en hardware de consumo.

La relevancia actual reside en su enfoque practico: no compite en razonamiento general, sino en la calidad de la completacion exacta en escenarios reales de repositorio, con benchmarks propios (Tier 1 y Tier 2) que miden tanto coincidencia exacta como ejecutabilidad del codigo generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune de Qwen2.5-Coder-1.5B |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos BF16; existe edicion MLX-8bit certificada) |
| Idiomas soportados | code (codigo); capacidades conversacionales segun tags |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); edicion MLX separada |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen2 (transformer decoder-only) de Qwen2.5-Coder-1.5B y se somete a un proceso de destilacion desde un profesor de 32B, segun indica la model card. El entrenamiento se orienta a tareas de fill-in-the-middle con contexto de repositorio, lo que implica el uso de formatos de prompt PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle). La model card menciona una edicion para Apple Silicon que emplea decodificacion especulativa EAGLE-3 v2 sin perdida, lo que sugiere que el autor tambien ha trabajado en optimizacion de inferencia para latencia baja en editor.

No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La informacion disponible tampoco especifica la longitud de contexto nativa del modelo ni los detalles del proceso de destilacion (temperatura, funcion de perdida, etc.).

## Capacidades
- Generacion de codigo y completado de codigo en modo fill-in-the-middle (FIM), con soporte de formatos PSM y SPM.
- Autocompletado en editor con contexto de repositorio, orientado a latencia baja (30,4 ms por pulsacion en caliente con MLX).
- Capacidades conversacionales segun los tags de la model card, aunque el foco principal es la completacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a codigo; no se especifican lenguajes naturales soportados.
- Capacidades especiales: edicion Apple Silicon con decodificacion especulativa EAGLE-3 v2; pesos BF16 y variante MLX-8bit.

## Casos de uso
- Autocompletado en IDE: el modelo esta disenado para completar codigo en el punto del cursor con contexto de repositorio, usando formatos PSM/SPM. Su latencia de 30,4 ms en caliente con MLX lo hace adecuado para sugerencias en tiempo real mientras se escribe.
- Asistentes de codigo en local para desarrolladores: al caber en hardware de consumo y ejecutarse con MLX en Apple Silicon, permite un asistente privado sin enviar codigo a la nube.
- Generacion de tests y fragmentos ejecutables: su rendimiento en Tier-2A (90,0% pass@1 en 80 casos ejecutables) sugiere utilidad para generar codigo que debe compilar y ejecutarse correctamente en tareas acotadas.
- Integracion en pipelines de CI/CD para sugerencias de parches: puede emplearse para proponer completaciones en revisiones de codigo, aunque el pass@1 en repositorios reales (12,5% en Tier-2B) limita su uso sin supervision humana.
- Educacion y formacion en programacion: permite explicar y completar ejemplos de codigo en multiples lenguajes (11 lenguajes en el benchmark Tier 1), con la ventaja de ejecucion local.
- Prototipado rapido de herramientas de completado: al ser un modelo pequeno (1,5B) con licencia Apache 2.0, es sencillo de integrar en prototipos y productos internos sin coste de licencia.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en BF16 o MLX-8bit, encaja en escenarios donde el codigo no puede salir de la maquina.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 langs) | Exact Match (Mixed PSM/SPM, MLX-8bit Certified) | 37,99 |
| Wisp Blind Tier-1 Repo-Context FIM | Exact Match (SPM Warm-Cache Order) | 40,64 |
| Tier-2A Executable (n=80, 8 langs) | pass@1 | 90,0 |
| Tier-2B Real-Repo (n=240, 8 langs) | pass@1 | 12,5 |

Los resultados son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos BF16 ocupan aproximadamente 3,09 GB; en la practica se necesita algo mas para el contexto y el runtime. Con cuantizacion de 8 bits (edicion MLX) el uso es inferior.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, es viable en GPUs de consumo con suficiente memoria.
- Cabe en GPU de consumo: si, dado el tamano de 1,5B parametros; la edicion MLX esta pensada para Apple Silicon.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), endpoints compatibles; edicion MLX para Apple Silicon. No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: 30,4 ms por pulsacion en caliente con MLX segun la model card; no se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro | 1,54B | no disponible | FIM / autocompletado | Apache 2.0 |
| Qwen2.5-Coder-1.5B (base) | 1,5B | no disponible | Codigo general | Apache 2.0 |
| Alternativas de completado FIM de tamano similar | no disponible | no disponible | FIM | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El pass@1 en repositorios reales (Tier-2B) es del 12,5%, lo que indica que las completaciones en contextos reales complejos requieren supervision humana.
- El modelo esta especializado en codigo; su utilidad fuera de tareas de programacion es limitada.
- No se detalla la longitud de contexto, lo que dificulta planificar su uso en repositorios grandes.
- Riesgo de alucinacion en codigo: puede generar APIs o funciones inexistentes; conviene validar con tests.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-Coder-1.5B conviene revisar las condiciones del modelo base.
- La edicion MLX y la decodificacion especulativa EAGLE-3 v2 son especificas de Apple Silicon; en otras plataformas el rendimiento puede diferir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Edicion Apple Silicon (MLX): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Coleccion de la familia Wisp: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
