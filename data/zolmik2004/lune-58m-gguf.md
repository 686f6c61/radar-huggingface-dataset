# ZolMik2004/Lune-58M-GGUF

## Resumen

Lune-58M-GGUF es la version cuantizada en formato GGUF (concretamente F16) del modelo Lune-58M, un asistente conversacional experimental y de muy pequeno tamano (57,8 millones de parametros) desarrollado por ZolMik2004. El modelo esta disenado para conversacion en ruso e ingles, con soporte opcional de vision mediante un codificador de imagenes de 25,9 millones de parametros que se distribuye como archivo `mmproj` separado.

Su interes practico radica en que cabe en practicamente cualquier equipo: el archivo principal pesa 117 MB y el codificador visual 54 MB, lo que permite ejecutarlo en CPU, movil o GPUs de gama baja mediante llama.cpp. Ademas incorpora funcionalidades poco habituales en modelos de este tamano, como tres niveles de esfuerzo de razonamiento (`none`, `low`, `high`), tool calling al estilo Hermes y una ventana de contexto de 16K tokens.

El modelo es de codigo abierto bajo licencia Apache 2.0, lo que facilita su uso comercial e integracion en prototipos y pruebas de concepto en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ZolMik2004/Lune-58M; incluye codificador visual opcional de 25,9M parametros) |
| Parametros totales | 57.778.632 (57,8M); +25,9M del codificador visual |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 16.384 tokens (16K) |
| Tipos de cuantizacion | F16 en este repositorio (conversion GGUF) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos `Lune-58M-F16.gguf` y `mmproj-Lune-58M-F16.gguf` |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo base en la informacion disponible. Se trata de un modelo transformer de 57,8 millones de parametros, con un codificador visual opcional de 25,9 millones de parametros operado a traves del archivo `mmproj` de llama.cpp.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card indica que el modelo soporta tres niveles de esfuerzo de razonamiento (`none`, `low`, `high`), tool calling con formato Hermes y multimodalidad texto-imagen para lectura de texto en imagenes. Para benchmarks, detalles de entrenamiento y limitaciones completas, el autor remite a la model card del modelo original.

## Capacidades

- Conversacion multi-turno en ruso e ingles.
- Tres niveles de esfuerzo de razonamiento configurable: `none`, `low` y `high` (etiquetas think internas en la model card).
- Tool calling con formato estilo Hermes, apto para function calling.
- Capacidades de agentes y razonamiento multi-paso (limitadas por el tamano del modelo).
- Vision: lectura de texto en imagenes y respuesta a preguntas sobre ellas, requiriendo el archivo `mmproj` opcional.
- Contexto de 16K tokens.
- API compatible con OpenAI mediante `llama-server`.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede desplegarse en minutos con llama-server y ofrecer una API compatible con OpenAI para validar flujos antes de escalar a modelos grandes.
- Ejecucion local en dispositivos con recursos limitados: con 117 MB de pesos, es viable en Raspberry Pi, moviles o portatiles sin GPU para demos y pruebas de integracion.
- Clasificacion y enrutado ligero con tool calling: el soporte de tool calling Hermes permite usarlo como componente de enrutamiento o extraccion de argumentos en pipelines de agentes.
- Lectura de texto en imagenes (OCR asistido): con el codificador visual habilitado, puede responder preguntas sobre capturas o documentos simples en entornos sin conexion.
- Educacion y experimentacion con tecnicas de razonamiento: los tres niveles de esfuerzo permiten estudiar el comportamiento de cadenas de razonamiento en un modelo de escala reducida.
- Asistentes bilingues ruso-ingles en entornos privados: su ejecucion completamente local es adecuada para escenarios de confidencialidad donde no se puede llamar a una API externa.
- Testing de infraestructura de inferencia: util como modelo "smoke test" para validar despliegues de llama.cpp, vLLM-compatibles o gateways de API antes de cargar modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo original para consultar benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano (117 MB el modelo y 54 MB el codificador visual en F16) la inferencia cabe en menos de 1 GB de memoria en cualquier cuantizacion razonable.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas o moviles) es suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU y tambien en CPU sola.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soporte explicito; con la API compatible con OpenAI servida en `http://localhost:8080`. Otros runtimes GGUF (Ollama, entre otros) serian teoricamente compatibles, aunque no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

Comando de referencia de la model card:

```bash
llama-server \
  -m Lune-58M-F16.gguf \
  --mmproj mmproj-Lune-58M-F16.gguf \
  --jinja -c 16384 --port 8080
```

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmark ni comparativas con modelos de la misma categoria (tamano ~50-100M o asistentes edge multilingues).

## Limitaciones y advertencias

- Modelo muy pequeno (57,8M): comete errores factuales con frecuencia.
- Rendimiento debil en matematicas y razonamiento de cadena largo.
- Sin safety tuning: no dispone de alineamiento de seguridad; conviene filtrar y supervisar las salidas antes de exponerlo a usuarios finales.
- Soporte limitado a ruso e ingles; otros idiomas no estan contemplados.
- La multimodalidad requiere cargar el archivo `mmproj`; sin el, solo funciona texto.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso.
- Las funciones de tool calling y razonamiento deben validarse en el caso concreto, dado el tamano reducido del modelo.
- No se han publicado benchmarks en la informacion disponible; la evaluacion de calidad debe realizarse por cuenta del usuario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ZolMik2004/Lune-58M-GGUF
- Modelo base: https://huggingface.co/ZolMik2004/Lune-58M
- Logo (recurso del modelo base): https://huggingface.co/ZolMik2004/Lune-58M/resolve/main/assets/lune-logo.png
